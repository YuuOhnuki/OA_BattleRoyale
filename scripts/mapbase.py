#!/usr/bin/env python3
"""OA Battle Royale 1.9.306: 5マップの生成で共通の部品（地形のノイズ・道・遮蔽物・鉱石・開始地点・書き出し）。
建物の部品と検査は citykit.py。"""
import os, sys, json, math, time
import numpy as np
import mapkit as mk
import citykit as ck
from mapkit import Canvas, HALF, OFF, N, passable, PLAY_HALF
from citykit import M, Frame, Kit

X, Z = np.meshgrid(np.arange(-OFF, OFF + 1), np.arange(-OFF, OFF + 1), indexing='ij')


def smooth(scale, seed):
    r = np.random.default_rng(seed); k = N // scale + 3; a = r.random((k, k))
    xs = np.linspace(0, k - 3, N); i = xs.astype(int); f = xs - i; f = f * f * (3 - 2 * f)
    return (a[i][:, i] * (1 - f)[:, None] * (1 - f)[None, :] + a[i + 1][:, i] * f[:, None] * (1 - f)[None, :]
            + a[i][:, i + 1] * (1 - f)[:, None] * f[None, :] + a[i + 1][:, i + 1] * f[:, None] * f[None, :])


def blob(cx, cz, rad, amp, power=1.5):
    d = np.hypot(X - cx, Z - cz) / rad
    return amp * np.clip(1 - d, 0, 1) ** power


def seg_dist(px, pz, ax, az, bx, bz):
    vx, vz = bx - ax, bz - az; L = vx * vx + vz * vz or 1
    t = np.clip(((px - ax) * vx + (pz - az) * vz) / L, 0, 1)
    return np.hypot(px - (ax + t * vx), pz - (az + t * vz))


def poly_dist(pts):
    d = np.full(X.shape, 1e9)
    for (a, b) in zip(pts, pts[1:]): d = np.minimum(d, seg_dist(X, Z, a[0], a[1], b[0], b[1]))
    return d


def flatten(H, cx1, cz1, cx2, cz2, y, blend=10):
    """長方形 (cx1,cz1)-(cx2,cz2) を高さ y に、まわり blend で元の地形へなじませる（float の H を書き換える）。"""
    dx = np.maximum(np.maximum(cx1 - X, X - cx2), 0); dz = np.maximum(np.maximum(cz1 - Z, Z - cz2), 0)
    d = np.hypot(dx, dz); w = np.clip(1 - d / blend, 0, 1); w = w * w * (3 - 2 * w)
    return H * (1 - w) + y * w


class Ground:
    """高さの地図から地形を作る。H[x,z] は地面の一番上のブロックの y。"""

    def __init__(self, cv, H, top, sub, stone='minecraft:stone', deep='minecraft:deepslate', sub_depth=3, bottom=None):
        self.cv = cv; self.H = H.astype(int)
        y0 = cv.y0
        tid = np.vectorize(lambda b: cv.P(b))(top) if top.dtype.kind in 'UO' else top
        sid = np.vectorize(lambda b: cv.P(b))(sub) if sub.dtype.kind in 'UO' else sub
        st, dp = cv.P(stone), cv.P(deep)
        bot = y0 if bottom is None else bottom
        for iy in range(cv.ny):
            y = iy + y0
            if y < bot: continue
            col = np.where(y < self.H - sub_depth, dp if y < y0 + 8 else st, np.where(y < self.H, sid, np.where(y == self.H, tid, 0))).astype(np.uint16)
            cv.g[:, :, iy] = np.where(col > 0, col, cv.g[:, :, iy])

    def h(self, x, z):
        x = max(-HALF, min(HALF, int(x))); z = max(-HALF, min(HALF, int(z)))
        return int(self.H[x + OFF, z + OFF])

    def top_y(self, x, z):
        """今のキャンバスでの地面（通れない一番上）。"""
        return self.cv.top_y(int(x), int(z))


def level_site(kit, G, x1, z1, x2, z2, y, fill='minecraft:dirt', top='minecraft:grass_block', margin=3, clear_to=None):
    """敷地を y にならす（下は埋め、上は削る）。まわり margin は斜面。地形の高さ G.H も書き換える。"""
    cv = kit.cv
    x1, x2 = sorted((x1, x2)); z1, z2 = sorted((z1, z2))
    for x in range(x1 - margin, x2 + margin + 1):
        for z in range(z1 - margin, z2 + margin + 1):
            if not cv.inb(x, z): continue
            d = max(x1 - x, x - x2, z1 - z, z - z2, 0)
            h0 = G.h(x, z)
            t = y if d == 0 else int(round(y + (h0 - y) * (d / (margin + 1))))
            if d > 0 and kit.claimed[x + OFF, z + OFF]: continue
            if t > h0:
                tb = cv.get(x, h0, z)
                kit.col(x, z, h0, t - 1, fill, lock=False); cv.put(x, t, z, top if d == 0 else (tb if 'water' not in tb else top))
            elif t < h0:
                tb = cv.get(x, h0, z)
                top_b = top if d == 0 or 'leaves' in tb or 'log' in tb else tb
                kit.col(x, z, t + 1, (clear_to if clear_to is not None else h0 + 12), 'minecraft:air', lock=False)
                cv.put(x, t, z, top_b)
            G.H[x + OFF, z + OFF] = t


def road(kit, G, pts, width=5, walk=2, asphalt='minecraft:gray_concrete', line='minecraft:white_concrete', side='minecraft:polished_andesite',
         curb=None, lamps=14, lamp_wall='minecraft:andesite_wall', claim=True, keep_h=False, smooth_h=True, dashed=True, mark=None):
    """道（車道 width ＋両側の歩道 walk）。地面の高さに沿い、坂は1マス以下ずつ。道の上の空間を空ける。戻り値は中心線の点。"""
    cv = kit.cv
    cen = []
    for (a, b) in zip(pts, pts[1:]):
        c = ck.line4(a, b)
        cen += c if not cen else c[1:]
    hs = [G.h(x, z) for x, z in cen]
    if smooth_h:
        # 移動平均で坂をならす
        k = 6; hs2 = []
        for i in range(len(hs)):
            seg = hs[max(0, i - k):i + k + 1]; hs2.append(int(round(sum(seg) / len(seg))))
        hs = hs2
        for i in range(1, len(hs)):
            if hs[i] - hs[i - 1] > 1: hs[i] = hs[i - 1] + 1
            if hs[i - 1] - hs[i] > 1: hs[i] = hs[i - 1] - 1
    half = width // 2 + walk
    done = {}
    for i, (x, z) in enumerate(cen):
        # 進む向き
        j = min(len(cen) - 1, i + 1); jj = max(0, i - 1)
        dxv, dzv = cen[j][0] - cen[jj][0], cen[j][1] - cen[jj][1]
        major_x = abs(dxv) >= abs(dzv)
        for o in range(-half, half + 1):
            for o2 in ((0,) if True else ()):
                cx, cz = (x, z + o) if major_x else (x + o, z)
                if not cv.inb(cx, cz): continue
                y = hs[i]
                if (cx, cz) in done and done[(cx, cz)][0] >= y and abs(o) >= done[(cx, cz)][1]: continue
                done[(cx, cz)] = (y, abs(o))
                inner = abs(o) <= width // 2
                b = asphalt if inner else side
                if inner and line and o == 0 and dashed and (i // 3) % 2 == 0 and width >= 5: b = line
                h0 = G.h(cx, cz)
                if h0 < y: kit.col(cx, cz, h0 + 1, y - 1, 'minecraft:dirt' if h0 > -40 else 'minecraft:stone', lock=False)
                kit.col(cx, cz, y + 1, y + 6, 'minecraft:air', lock=False)
                cv.put(cx, y, cz, b)
                G.H[cx + OFF, cz + OFF] = y
                if claim: kit.claimed[cx + OFF, cz + OFF] = True
                if mark is not None: mark[cx + OFF, cz + OFF] = True
    # 街灯（歩道の外側の端）
    if lamps:
        for i in range(lamps // 2, len(cen), lamps):
            x, z = cen[i]
            j = min(len(cen) - 1, i + 1); jj = max(0, i - 1)
            major_x = abs(cen[j][0] - cen[jj][0]) >= abs(cen[j][1] - cen[jj][1])
            for s in ((1,) if (i // lamps) % 2 else (-1,)):
                cx, cz = (x, z + s * half) if major_x else (x + s * half, z)
                if cv.inb(cx, cz):
                    y = G.h(cx, cz)
                    if passable(cv.get(cx, y + 1, cz)) and not kit.locked(cx, y + 1, cz):
                        kit.lamp(cx, y + 1, cz, lamp_wall)
    return cen, hs


# ====================================================================== 遮蔽物（数えるもの）
def _fp(kit, x1, z1, x2, z2, kind, margin=1):
    return kit.reserve(x1, z1, x2, z2, kind, kind, 'cover', margin, edge=6)


def car(kit, G, x, z, axis='x', color='red'):
    """乗用車（3×2×2）。車体は色付きコンクリート、窓は色付きガラス、タイヤは黒い羊毛…ではなく黒いコンクリート。"""
    L, W = (5, 3) if axis == 'x' else (3, 5)
    if not _fp(kit, x, z, x + L - 1, z + W - 1, 'car', 0): return False
    y = max(G.h(x + a, z + b) for a in range(L) for b in range(W)) + 1
    f = Frame(kit, x, y, z, 5, 3, 0 if axis == 'x' else 1)
    body = f'minecraft:{color}_concrete'
    f.box(0, 0, 0, 4, 0, 2, body)
    for (a, b) in ((0, 0), (4, 0), (0, 2), (4, 2)): f.put(a, 0, b, 'minecraft:black_concrete')
    f.box(1, 1, 0, 3, 1, 2, 'minecraft:black_stained_glass')
    f.put(0, 1, 1, f'minecraft:{color}_concrete'); f.put(4, 1, 1, f'minecraft:{color}_concrete')
    f.box(1, 1, 1, 3, 1, 1, body)
    for a in range(5):
        for b in range(3):
            xx, zz = f.xz(a, b); kit.col(xx, zz, G.h(xx, zz) + 1, y - 1, 'minecraft:black_concrete')
    return True


def van(kit, G, x, z, axis='x', color='white'):
    L, W = (6, 3) if axis == 'x' else (3, 6)
    if not _fp(kit, x, z, x + L - 1, z + W - 1, 'van', 0): return False
    y = max(G.h(x + a, z + b) for a in range(L) for b in range(W)) + 1
    f = Frame(kit, x, y, z, 6, 3, 0 if axis == 'x' else 1)
    f.box(0, 0, 0, 5, 2, 2, f'minecraft:{color}_concrete')
    f.box(5, 1, 0, 5, 1, 2, 'minecraft:black_stained_glass')
    for (a, b) in ((0, 0), (5, 0), (0, 2), (5, 2), (1, 0), (1, 2)): f.put(a, 0, b, 'minecraft:black_concrete')
    for a in range(6):
        for b in range(3):
            xx, zz = f.xz(a, b); kit.col(xx, zz, G.h(xx, zz) + 1, y - 1, 'minecraft:black_concrete')
    return True


def container(kit, G, x, z, axis='x', color='blue', stack=1, open_end=True):
    """輸送用コンテナ（7×3×3）。片側の端を開けて中に入れる（中にチェストを置ける）。戻り値は中の床の座標か None。"""
    L, W = (7, 3) if axis == 'x' else (3, 7)
    if not _fp(kit, x, z, x + L - 1, z + W - 1, 'container', 1): return None
    y = max(G.h(x + a, z + b) for a in range(L) for b in range(W)) + 1
    f = Frame(kit, x, y, z, 7, 3, 0 if axis == 'x' else 1)
    for s in range(stack):
        yb = s * 3
        f.box(0, yb, 0, 6, yb + 2, 2, f'minecraft:{color}_terracotta')
        for a in range(0, 7, 2): f.box(a, yb, 0, a, yb + 2, 0, f'minecraft:{color}_concrete'); f.box(a, yb, 2, a, yb + 2, 2, f'minecraft:{color}_concrete')
        f.box(1, yb + 1, 1, 5 if not open_end else 6, yb + 1, 1, 'minecraft:air')
    for a in range(7):
        for b in range(3):
            xx, zz = f.xz(a, b); kit.col(xx, zz, G.h(xx, zz) + 1, y - 1, 'minecraft:gravel')
    if open_end and stack >= 1:
        f.box(1, 1, 1, 6, 2, 1, 'minecraft:air')
        x2, y2, z2 = f.at(6, 1, 1); kit.clear_need(x2, y2, z2)
        return f
    return None


def crates(kit, G, x, z, n=None, mat='minecraft:barrel[facing=up]', kind='crates'):
    """木箱・樽の山（2×2〜3×2、高さ1〜2）。"""
    n = n or int(kit.rng.integers(3, 6))
    if not _fp(kit, x, z, x + 2, z + 1, kind, 1): return False
    y = G.h(x, z) + 1
    cells = [(0, 0), (1, 0), (2, 0), (0, 1), (1, 1)][:n]
    for i, (a, b) in enumerate(cells):
        yy = max(G.h(x + a, z + b) + 1, y)
        kit.col(x + a, z + b, G.h(x + a, z + b) + 1, yy, mat if i % 2 else 'minecraft:spruce_planks' if 'barrel' in mat else mat)
        if i < 2: kit.put(x + a, yy + 1, z + b, mat)
    return True


def low_wall(kit, G, x, z, L=6, axis='x', mat='minecraft:stone_bricks', top='minecraft:stone_brick_slab', kind='low_wall'):
    """低い壁（高さ1.5：体を隠せる）。"""
    x2, z2 = (x + L - 1, z) if axis == 'x' else (x, z + L - 1)
    if not _fp(kit, x, z, x2, z2, kind, 1): return False
    for i in range(L):
        cx, cz = (x + i, z) if axis == 'x' else (x, z + i)
        y = G.h(cx, cz) + 1
        kit.put(cx, y, cz, mat); kit.put(cx, y + 1, cz, top)
    return True


def boulder(kit, G, x, z, r=2.4, mats=('stone', 'andesite', 'cobblestone', 'mossy_cobblestone'), kind='rock', ore=None):
    R = int(math.ceil(r))
    if not _fp(kit, x - R, z - R, x + R, z + R, kind, 0): return False
    y0 = G.h(x, z)
    cells = []
    for dx in range(-R, R + 1):
        for dz in range(-R, R + 1):
            for dy in range(0, R + 1):
                d = math.sqrt(dx * dx + dz * dz * 1.1 + (dy * 1.5) ** 2)
                if d <= r + kit.rng.random() * 0.6 - 0.3:
                    b = 'minecraft:' + mats[int(kit.rng.integers(0, len(mats)))]
                    kit.put(x + dx, y0 + 1 + dy, z + dz, b); cells.append((x + dx, y0 + 1 + dy, z + dz))
    if ore and cells:
        # 外から見える面のブロックを鉱石に
        vis = [c for c in cells if kit.cv.get(c[0], c[1] + 1, c[2]) == 'minecraft:air' or kit.cv.get(c[0] + 1, c[1], c[2]) == 'minecraft:air']
        kit.rng.shuffle(vis)
        for c in vis[:ore[1]]:
            kit.cv.ore(c[0], c[1], c[2], ore[0])
    return True


def fallen_log(kit, G, x, z, L=6, axis='x', log='minecraft:oak_log'):
    x2, z2 = (x + L - 1, z) if axis == 'x' else (x, z + L - 1)
    if not _fp(kit, x, z, x2, z2, 'log', 1): return False
    for i in range(L):
        cx, cz = (x + i, z) if axis == 'x' else (x, z + i)
        kit.put(cx, G.h(cx, cz) + 1, cz, f"{log}[axis={axis}]")
    kit.put(x2, G.h(x2, z2) + 2, z2, 'minecraft:moss_carpet') if axis == 'x' else None
    return True


def hay(kit, G, x, z):
    if not _fp(kit, x, z, x + 1, z + 1, 'hay', 1): return False
    y = max(G.h(x + a, z + b) for a in range(2) for b in range(2)) + 1
    for a in range(2):
        for b in range(2): kit.col(x + a, z + b, G.h(x + a, z + b) + 1, y, 'minecraft:hay_block[axis=y]')
    kit.put(x, y + 1, z, 'minecraft:hay_block[axis=x]')
    return True


def barrier(kit, G, x, z, L=5, axis='x', mat='minecraft:smooth_stone', kind='barrier'):
    """道の工事用の柵（コンクリートの仕切り）。"""
    return low_wall(kit, G, x, z, L, axis, mat, 'minecraft:smooth_stone_slab', kind)


def pipe_run(kit, G, x, z, L=8, axis='x', mat='minecraft:waxed_copper_block', kind='pipes'):
    """地面に置いた太い管（高さ2の遮蔽物。支えつき）。"""
    x2, z2 = (x + L - 1, z) if axis == 'x' else (x, z + L - 1)
    if not _fp(kit, x, z, x2, z2, kind, 1): return False
    y = max(G.h(x + (i if axis == 'x' else 0), z + (0 if axis == 'x' else i)) for i in range(L)) + 1
    for i in range(L):
        cx, cz = (x + i, z) if axis == 'x' else (x, z + i)
        kit.col(cx, cz, G.h(cx, cz) + 1, y - 1, 'minecraft:polished_blackstone')
        kit.put(cx, y, cz, mat); kit.put(cx, y + 1, cz, mat if i % 4 else 'minecraft:waxed_cut_copper')
    return True


def tree(kit, G, x, z, kind='oak', h=None):
    """木（自然物、敷地は避ける）。"""
    cv = kit.cv
    if kit.claimed[x + OFF, z + OFF]: return False
    y = G.h(x, z)
    gb = cv.get(x, y, z)
    if not any(k in gb for k in ('grass', 'dirt', 'podzol', 'moss', 'snow', 'nylium', 'end_stone', 'mycelium', 'sand', 'stone', 'netherrack', 'soul', 'calcite')): return False
    h = h or int(kit.rng.integers(5, 8))   # 葉の一番下は地面から4マス以上（斜面でも頭がつかえない）
    logs = {'oak': 'oak_log', 'birch': 'birch_log', 'spruce': 'spruce_log', 'dark': 'dark_oak_log', 'cherry': 'cherry_log', 'jungle': 'jungle_log',
            'acacia': 'acacia_log', 'crimson': 'crimson_stem', 'warped': 'warped_stem', 'mangrove': 'mangrove_log', 'pale': 'pale_oak_log'}
    leaves = {'oak': 'oak_leaves', 'birch': 'birch_leaves', 'spruce': 'spruce_leaves', 'dark': 'dark_oak_leaves', 'cherry': 'cherry_leaves', 'jungle': 'jungle_leaves',
              'acacia': 'acacia_leaves', 'crimson': 'nether_wart_block', 'warped': 'warped_wart_block', 'mangrove': 'mangrove_leaves', 'pale': 'pale_oak_leaves'}
    lg = 'minecraft:' + logs[kind]; lv = 'minecraft:' + leaves[kind] + ('[persistent=true,distance=1,waterlogged=false]' if 'leaves' in leaves[kind] else '')
    for k in range(1, h + 1):
        if not kit.soft_put(x, y + k, z, lg): return False
    if kind == 'spruce':
        for k in range(2, h + 2):
            rr = max(0, (h + 2 - k) // 2)
            for dx in range(-rr, rr + 1):
                for dz in range(-rr, rr + 1):
                    if abs(dx) + abs(dz) <= rr + 0 and (dx or dz) and cv.get(x + dx, y + k, z + dz) == 'minecraft:air': kit.soft_put(x + dx, y + k, z + dz, lv)
        kit.soft_put(x, y + h + 1, z, lv); kit.soft_put(x, y + h + 2, z, lv)
    else:
        rr = 2 if kind != 'dark' else 3
        for dy in range(-1, 3):
            r2 = rr if dy < 2 else rr - 1
            for dx in range(-r2, r2 + 1):
                for dz in range(-r2, r2 + 1):
                    if dx * dx + dz * dz <= r2 * r2 + 1 and cv.get(x + dx, y + h + dy, z + dz) == 'minecraft:air' and kit.rng.random() > 0.08:
                        kit.soft_put(x + dx, y + h + dy, z + dz, lv)
    return True


# ====================================================================== 鉱石
def ores_on_faces(kit, G, n, area, kinds=(1, 3), host=('stone', 'andesite', 'tuff', 'deepslate', 'cobblestone', 'basalt', 'blackstone', 'netherrack', 'end_stone', 'calcite', 'granite', 'diorite'),
                  min_sep=5, tries=40000):
    """外から見える岩の面（横か上が空気）を鉱石にする。area(x,z)→True の範囲。"""
    cv = kit.cv; placed = 0; used = []
    t = 0
    while placed < n and t < tries:
        t += 1
        x, z = int(kit.rng.integers(-PLAY_HALF + 6, PLAY_HALF - 5)), int(kit.rng.integers(-PLAY_HALF + 6, PLAY_HALF - 5))
        if not area(x, z): continue
        if any(abs(x - a) + abs(z - b) < min_sep for a, b in used[-400:]): continue
        y = cv.top_y(x, z)
        if y is None: continue
        # 上が空いた岩、または崖の面
        cand = []
        for yy in range(y, y - 12, -1):
            b = cv.get(x, yy, z)
            if not any(h in b for h in host) or 'wall' in b or 'stairs' in b or 'slab' in b: continue
            if kit.locked(x, yy, z): continue
            open_ = cv.get(x, yy + 1, z) == 'minecraft:air' or any(cv.get(x + dx, yy, z + dz) in ('minecraft:air', 'minecraft:cave_air') for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            if open_: cand.append(yy)
        if not cand: continue
        yy = cand[int(kit.rng.integers(0, len(cand)))]
        cv.ore(x, yy, z, kinds[placed % len(kinds)]); used.append((x, z)); placed += 1
    return placed


# ====================================================================== 開始地点
def spawn_candidates(kit, G, area, step=6, void_ok=False):
    out = []
    cv = kit.cv
    for x in range(-PLAY_HALF + 16, PLAY_HALF - 15, step):
        for z in range(-PLAY_HALF + 16, PLAY_HALF - 15, step):
            if not area(x, z): continue
            y = cv.top_y(x, z)
            if y is None: continue
            b = cv.get(x, y, z)
            if any(k in b for k in ('leaves', 'water', 'lava', 'glass', 'slab', 'stairs', 'fence', 'wall', 'magma', 'chest', 'log', 'wart', 'stem', 'shroomlight', 'iron_bars', 'bone')): continue
            if kit.claimed[x + OFF, z + OFF] and not kit.rng.random() < 0.0: continue
            if kit.spawn_ok(x, y + 1, z, void_ok): out.append((x, y + 1, z))
    return out


def near_chest(cv, p, r=40):
    return any(math.hypot(p[0] - c[0], p[2] - c[2]) <= r for c in cv.chests + cv.riches)


# ====================================================================== 書き出し
def export(ROOT, key, dim, label, cv, kit, places, HEAD, Y0, TOP, SEED, tiles_dir, ns, supply_skip=(), png=None, extra=None, t0=None, check_kw=None, framework=False):
    """検査 → 失敗なら終了コード1（区画の関数は書かない）→ 区画・開始地点・補給の場所名・記録を書く。"""
    kit.connect()
    rep, det = kit.check(**(check_kw or {}))
    out_rep = dict(rep); out_rep['places'] = len(places)
    out_rep['gen_seconds'] = round(time.time() - t0, 1) if t0 else None
    os.makedirs(f"{ROOT}/work/renewal", exist_ok=True)
    json.dump({'report': out_rep, 'details': det}, open(f"{ROOT}/work/renewal/check_{key}.json", 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
    if png: mk.render(cv, png, 2)
    if rep['fatal']:
        np.savez_compressed(f"{ROOT}/work/renewal/fail_{key}.npz", grid=cv.g, palette=np.array(cv.pal), y0=cv.y0)
        print('検査に失敗:', rep['fatal']); sys.exit(1)
    if framework: mk.write_framework(ROOT)
    lines = mk.write_tiles(ROOT, tiles_dir, ns, cv, head=HEAD, extra=extra)
    MD = f"{ROOT}/data/oa/function/maps/{key}"; os.makedirs(MD, exist_ok=True)
    mk.write_post(f"{MD}/post.mcfunction", dim, label, cv.spawns, places, HEAD)
    mk.write_supply_region(f"{MD}/supply_region.mcfunction", [p for p in places if p[2] not in supply_skip], HEAD)
    np.savez_compressed(f"{ROOT}/source/map_{key}_target.npz", grid=cv.g, palette=np.array(cv.pal), y0=Y0)
    man = {'size': [N, N], 'gen_half': HALF, 'play_half': PLAY_HALF, 'border': mk.BORDER, 'y_range': [Y0, TOP], 'seed': SEED, 'chests': cv.chests, 'rich': cv.riches,
           'ores': cv.ores, 'spawn_points': cv.spawns, 'places': places, 'pois': kit.pois, 'validation': out_rep, 'bridges': kit.bridges}
    name = 'MAP_MANIFEST.json' if key == 'br' else f'MAP_{key.upper()}_MANIFEST.json'
    json.dump(man, open(f"{ROOT}/{name}", 'w', encoding='utf-8'), ensure_ascii=False, default=str)
    out_rep['lines'] = lines
    print(json.dumps(out_rep, ensure_ascii=False))
    return out_rep
