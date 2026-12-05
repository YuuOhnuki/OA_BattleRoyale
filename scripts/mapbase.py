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


# ====================================================================== 1.9.307：ランドマーク・地点ごとの偏り・鉱脈
ORE_HOST = ('stone', 'andesite', 'tuff', 'deepslate', 'cobblestone', 'basalt', 'blackstone', 'netherrack', 'end_stone', 'calcite', 'granite', 'diorite', 'dripstone')
ORE_BAD = ('brick', 'stairs', 'slab', 'wall', 'polished', 'smooth', 'chiseled', 'cut_', 'tile', 'pillar')
AIRS = ('minecraft:air', 'minecraft:cave_air')


def landmarks(kit, extra=3, sep=80):
    """地図に名前を出す地点：大きな地点すべて＋中くらいの地点から最大 extra 個（すでに選んだ地点から sep 以上離れた所を遠い順）。"""
    out = [(x, z, n) for (x, z, n, s) in kit.pois if s == 'large']
    med = [(x, z, n) for (x, z, n, s) in kit.pois if s == 'medium']
    for _ in range(extra):
        best = None
        for m in med:
            d = min((math.hypot(m[0] - a, m[1] - b) for a, b, _n in out), default=1e9)
            if d >= sep and (best is None or d > best[0]): best = (d, m)
        if not best: break
        out.append(best[1]); med.remove(best[1])
    return out


def _host_ok(b):
    return any(h in b for h in ORE_HOST) and not any(k in b for k in ORE_BAD) and 'ore' not in b


def _exposed(cv, x, y, z):
    return any(cv.get(x + a, y + b, z + c) in AIRS for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))


def _default_seed(kit, x, z, pick=None):
    cv = kit.cv
    y = cv.top_y(x, z)
    if y is None: return None
    cand = [yy for yy in range(y, y - 12, -1) if _host_ok(cv.get(x, yy, z)) and not kit.locked(x, yy, z) and _exposed(cv, x, yy, z)]
    if not cand: return None
    return cand[int(pick.integers(0, len(cand)))] if pick is not None else cand[0]


def landmark_roles(kit, n_ore=2, n_chest=2, r=40, seed_fn=None):
    """大きな地点に役割を付ける：鉱脈を置ける岩（seed_fn と同じ条件）の多い所から n_ore 個を『鉱石が多い』、
    残りの中心に近い順に n_chest 個を『チェストが多い』。戻り値 [(x, z, 名前, 'ore'|'chest'|'')]。"""
    L = [(x, z, n) for (x, z, n, s) in kit.pois if s == 'large']
    fn = seed_fn or (lambda x, z: _default_seed(kit, x, z))
    def rock(x0, z0):
        c = 0
        for x in range(x0 - r, x0 + r + 1, 3):
            for z in range(z0 - r, z0 + r + 1, 3):
                if (x - x0) ** 2 + (z - z0) ** 2 > r * r or abs(x) > PLAY_HALF - 6 or abs(z) > PLAY_HALF - 6: continue
                y = fn(x, z)
                if y is None: continue
                # 1.9.307：まわり（3×3×3）にも鉱石にできる岩が3個以上ある所だけ（ばらばらの石は鉱脈にならない）
                if sum(1 for a in (-1, 0, 1) for b in (-1, 0, 1) for e in (-1, 0, 1)
                       if _host_ok(kit.cv.get(x + a, y + b, z + e)) and not kit.locked(x + a, y + b, z + e) and _exposed(kit.cv, x + a, y + b, z + e)) >= 3: c += 1
        return c
    RS = {p: rock(p[0], p[1]) for p in L}
    def built(x0, z0):   # 同点なら建物の少ない所（岩を置く余地がある）
        a = kit.claimed[max(0, x0 - r + OFF):x0 + r + OFF, max(0, z0 - r + OFF):z0 + r + OFF]
        return float(a.mean()) if a.size else 1.0
    sc = sorted(L, key=lambda p: (-RS[p], built(p[0], p[1])))
    ore = sc[:n_ore]
    rest = sorted([p for p in L if p not in ore], key=lambda p: math.hypot(p[0], p[1]))
    chest = rest[:n_chest]
    return [(x, z, n, 'ore' if (x, z, n) in ore else 'chest' if (x, z, n) in chest else '') for (x, z, n) in L]


def bias_chests(kit, roles, ground_chest, sep_box, n_each=14, r=38, tries=5000):
    """『チェストが多い』地点のまわりに先に野外のチェストを置く（間隔を半分にして）。全体の数は各マップの上限のまま＝ほかの場所が減る。"""
    rng = kit.rng; base = sep_box[0]; sep_box[0] = max(6, base // 2); added = 0
    for (x0, z0, _n, role) in roles:
        if role != 'chest': continue
        got = 0; t = 0
        while got < n_each and t < tries:
            t += 1
            a = rng.random() * 2 * math.pi; d = 6 + rng.random() * (r - 6)
            x, z = int(x0 + math.cos(a) * d), int(z0 + math.sin(a) * d)
            if abs(x) > PLAY_HALF - 14 or abs(z) > PLAY_HALF - 14: continue
            if ground_chest(x, z): got += 1
        added += got
    sep_box[0] = base
    return added


def pick_riches(kit, roles, want=12, r=45, per_hot=3):
    """特別チェストを want 個にそろえる。足りない分は『チェストが多い』地点ごとに近くに per_hot 個まで先に格上げし、残りは会場全体から（特別どうし30以上離す）。"""
    cv, rng = kit.cv, kit.rng
    hot = [(x, z) for (x, z, _n, role) in roles if role == 'chest']
    def spaced(c, d): return all(math.hypot(c[0] - q[0], c[2] - q[2]) >= d for q in cv.riches)
    for a, b in hot:
        while len(cv.riches) < want and sum(1 for q in cv.riches if math.hypot(q[0] - a, q[2] - b) <= r) < per_hot:
            pool = [i for i, c in enumerate(cv.chests) if math.hypot(c[0] - a, c[2] - b) <= r and spaced(c, 10)]
            if not pool: break
            cv.riches.append(cv.chests.pop(pool[int(rng.integers(0, len(pool)))]))
    while len(cv.riches) < want and cv.chests:
        pool = [i for i, c in enumerate(cv.chests) if spaced(c, 30)] or list(range(len(cv.chests)))
        cv.riches.append(cv.chests.pop(pool[int(rng.integers(0, len(pool)))]))


def grow_vein(kit, x, y, z, kind, size):
    """(x,y,z) から、外から見える岩のブロックを size 個まで同じ種類の鉱石にする（かたまりで見つけやすく）。置いた数を返す。"""
    cv = kit.cv; todo = [(x, y, z)]; seen = {(x, y, z)}; n = 0
    while todo and n < size:
        i = int(kit.rng.integers(0, len(todo))); cx, cy, cz = todo.pop(i)
        b = cv.get(cx, cy, cz)
        if not _host_ok(b) or kit.locked(cx, cy, cz) or not _exposed(cv, cx, cy, cz): continue
        k = kind + 1 if ('deepslate' in b and kind in (1, 3)) else kind
        cv.ore(cx, cy, cz, k); n += 1
        for a, bb, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1), (1, 1, 0), (-1, 1, 0), (0, 1, 1), (0, 1, -1), (1, -1, 0), (-1, -1, 0), (0, -1, 1), (0, -1, -1)):
            q = (cx + a, cy + bb, cz + c)
            if q not in seen: seen.add(q); todo.append(q)
    return n


def ore_veins(kit, G, n, area, roles, kinds=(1, 3), near_share=0.6, r=40, vein=(4, 7), min_sep=8, tries=20000, seed_fn=None, outcrops=True):
    """1.9.307：鉱石を鉱脈（4〜7個のかたまり）で置く。n の約6割を『鉱石が多い』地点（半径 r）に等分し、残りは会場全体。
    seed_fn(x, z) → 鉱脈の起点の y（なければ None）。省略時は地表から下12段の、外から見える岩。"""
    cv, rng = kit.cv, kit.rng
    hot = [(x, z) for (x, z, _n, role) in roles if role == 'ore']
    seed_fn = seed_fn or (lambda x, z: _default_seed(kit, x, z, rng))
    veins = []; vi = [0]
    def one(x, z, budget):
        if abs(x) > PLAY_HALF - 6 or abs(z) > PLAY_HALF - 6 or not area(x, z): return 0
        if any(abs(x - p) + abs(z - q) < min_sep for p, q in veins): return 0
        y = seed_fn(x, z)
        if y is None: return 0
        got = grow_vein(kit, x, y, z, kinds[vi[0] % len(kinds)], min(budget, int(rng.integers(vein[0], vein[1] + 1))))
        if got >= 2 or (got and budget <= 1):
            veins.append((x, z)); vi[0] += 1; return got
        if got:   # 1個だけの鉱脈は戻す（かたまりにならない）
            o = cv.ores.pop(); cv.put(o[0], o[1], o[2], _restore(cv, o))
        return 0
    placed = 0
    quota = int(n * near_share / len(hot)) if hot else 0
    for a, b in hot:
        got = 0; t = 0
        while got < quota and t < tries:
            t += 1; ang = rng.random() * 2 * math.pi; d = math.sqrt(rng.random()) * r
            got += one(int(a + math.cos(ang) * d), int(b + math.sin(ang) * d), quota - got)
        # 岩が少ない地点（駅など）は、鉱石の付いた岩を置いて足りない分を補う
        t = 0
        while got < quota and outcrops and t < 400:
            t += 1; ang = rng.random() * 2 * math.pi; d = 8 + math.sqrt(rng.random()) * (r - 8)
            x, z = int(a + math.cos(ang) * d), int(b + math.sin(ang) * d)
            if abs(x) > PLAY_HALF - 8 or abs(z) > PLAY_HALF - 8 or not area(x, z): continue
            if any(abs(x - p) + abs(z - q) < min_sep for p, q in veins): continue
            k0 = len(cv.ores)
            if boulder(kit, G, x, z, r=2.6, kind='ore_rock', ore=(kinds[vi[0] % len(kinds)], min(6, quota - got))):
                veins.append((x, z)); vi[0] += 1; got += len(cv.ores) - k0
        placed += got
        print('ore vein near', (a, b), 'quota', quota, 'got', got)
    t = 0
    while placed < n and t < tries * 3:
        t += 1
        placed += one(int(rng.integers(-PLAY_HALF + 6, PLAY_HALF - 5)), int(rng.integers(-PLAY_HALF + 6, PLAY_HALF - 5)), n - placed)
    return placed


def _restore(cv, o):
    """1個だけになった鉱石をまわりの岩に戻す。"""
    for a, b, c in ((0, -1, 0), (1, 0, 0), (-1, 0, 0), (0, 0, 1), (0, 0, -1), (0, 1, 0)):
        bb = cv.get(o[0] + a, o[1] + b, o[2] + c)
        if _host_ok(bb): return bb
    return 'minecraft:stone'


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
    # 1.9.308：チェストの前に置かれた家具（樽・木箱の山・板）を片付ける（内装の乱数で前をふさぐことがあった）
    FRONT = {'north': (0, -1), 'south': (0, 1), 'east': (1, 0), 'west': (-1, 0)}
    for (x, y, z) in cv.chests + cv.riches:
        b = cv.get(x, y, z)
        if 'chest' not in b: continue
        f = b.split('facing=')[1].split(',')[0].rstrip(']') if 'facing=' in b else 'north'
        dx, dz = FRONT.get(f, (0, -1))
        for yy in (y, y + 1):
            fb = cv.get(x + dx, yy, z + dz)
            if any(t in fb for t in ('barrel', 'planks', 'crafting_table', 'bookshelf', 'hay_block', 'composter', 'smoker', 'furnace', 'loom', 'flower_pot', 'cauldron')):
                cv.put(x + dx, yy, z + dz, 'minecraft:air')
    # 1.9.311：入ると出られない場所を探し、小さな窪み（水なし40マス以下）は床を上げて埋める。残りは記録して表示する
    import trapcheck as tc
    sp = min(cv.spawns, key=lambda s: s[0] * s[0] + s[2] * s[2]) if cv.spawns else (0, 0, 0)
    t_fill, t_walk, t_groups, t_cells = tc.fill_small(cv, (sp[0], sp[2]), keep=cv.chests + cv.riches)
    print('traps: filled', t_fill, 'remaining cells', t_cells, t_groups[:5])
    rep, det = kit.check(**(check_kw or {}))
    det = dict(det) if isinstance(det, dict) else {'check': det}
    det['traps'] = t_groups
    out_rep = dict(rep); out_rep['places'] = len(places); out_rep['landmarks'] = len(landmarks(kit))
    out_rep['trap_filled'] = t_fill; out_rep['trap_cells'] = t_cells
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
    # 1.9.307：試合中の地図の地点名と空中補給の場所名は、ランドマーク（大きな地点＋中くらいの地点を最大3つ）だけ
    lms = landmarks(kit)
    mk.write_post(f"{MD}/post.mcfunction", dim, label, cv.spawns, lms, HEAD)
    mk.write_supply_region(f"{MD}/supply_region.mcfunction", lms, HEAD)
    np.savez_compressed(f"{ROOT}/source/map_{key}_target.npz", grid=cv.g, palette=np.array(cv.pal), y0=Y0)
    man = {'size': [N, N], 'gen_half': HALF, 'play_half': PLAY_HALF, 'border': mk.BORDER, 'y_range': [Y0, TOP], 'seed': SEED, 'chests': cv.chests, 'rich': cv.riches,
           'ores': cv.ores, 'spawn_points': cv.spawns, 'places': places, 'landmarks': lms, 'roles': getattr(kit, 'roles', []), 'pois': kit.pois, 'validation': out_rep, 'bridges': kit.bridges}
    name = 'MAP_MANIFEST.json' if key == 'br' else f'MAP_{key.upper()}_MANIFEST.json'
    json.dump(man, open(f"{ROOT}/{name}", 'w', encoding='utf-8'), ensure_ascii=False, default=str)
    out_rep['lines'] = lines
    print(json.dumps(out_rep, ensure_ascii=False))
    return out_rep


# ------------------------------------------------------------------ 1.9.308：中央の「OA」ロゴとビーコン
OA_FONT = {
    'O': ['.###.', '#...#', '#...#', '#...#', '#...#', '#...#', '.###.'],
    'A': ['.###.', '#...#', '#...#', '#####', '#...#', '#...#', '#...#'],
}
OA_GLYPHS = (('O', 1), ('A', 8))   # 文字と左端の列（左右に1列の余白、O と A の間は2列）
OA_W, OA_H = 14, 9                  # 余白込みの大きさ（ピクセル）


def oa_pixels():
    """ロゴの (列, 行, 文字の番号)。行0が上（北／上端）。"""
    out = []
    for k, (ch, c0) in enumerate(OA_GLYPHS):
        for r, row in enumerate(OA_FONT[ch]):
            for c, v in enumerate(row):
                if v == '#': out.append((c0 + c, r + 1, k))
    return out


def oa_logo_floor(kit, cx, cz, y, scale=2, letters=('minecraft:ochre_froglight', 'minecraft:pearlescent_froglight'),
                  back='minecraft:black_concrete', rim='minecraft:white_concrete', beacon=False):
    """床に「OA」を埋め込む（床と同じ高さ。段差を作らない）。北が上、東へ向かって読む。
    置き換えるのは y が固い床で、上が通れるマスだけ（建物・柵・木の下は飛ばす。チェスト・液体は触らない）。
    beacon=True なら O と A の間の中心にビーコン（床と同じ高さ）と、その下に鉄ブロック3×3（プラグインが壊す・開くのを止める）。"""
    cv = kit.cv
    x0 = cx - OA_W * scale // 2; z0 = cz - OA_H * scale // 2
    on = {}
    for (c, r, k) in oa_pixels():
        for a in range(scale):
            for b in range(scale): on[(x0 + c * scale + a, z0 + r * scale + b)] = letters[k]
    n = 0
    for x in range(x0 - 1, x0 + OA_W * scale + 1):
        for z in range(z0 - 1, z0 + OA_H * scale + 1):
            if not cv.inb(x, z): continue
            edge = x in (x0 - 1, x0 + OA_W * scale) or z in (z0 - 1, z0 + OA_H * scale)
            b = rim if edge else on.get((x, z), back)
            cur = cv.get(x, y, z)
            if not cv.solid(x, y, z) or any(t in cur for t in ('chest', 'barrel', 'water', 'lava', 'ore')): continue
            if not passable(cv.get(x, y + 1, z)): continue
            cv.put(x, y, z, b); n += 1
    if beacon:
        bx, bz = cx, cz
        for dx in (-1, 0, 1):
            for dz in (-1, 0, 1): cv.put(bx + dx, y - 1, bz + dz, 'minecraft:iron_block')
        cv.put(bx, y, bz, 'minecraft:beacon')
        for yy in range(y + 1, cv.top + 1):   # 光の柱が通るよう、上を空ける
            if not passable(cv.get(bx, yy, bz)): cv.put(bx, yy, bz, 'minecraft:air')
    kit.covers['oa_logo'] += 1
    print('oa logo at', (cx, y, cz), 'cells', n, 'beacon' if beacon else '')
    return n


def oa_logo_ring(kit, cx, cz, r_out, r_in, ytop, letters=('minecraft:ochre_froglight', 'minecraft:pearlescent_froglight'), vscale=2, wall_ok=None):
    """円筒の外壁（中心 cx,cz、半径 r_in..r_out）の4面に「OA」を縦に埋め込む（壁と同じ面。出っ張らない）。上端の行が ytop。"""
    cv = kit.cv; n = 0
    for (nx, nz) in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        rx, rz = nz, -nx   # 外から見て右
        for (c, r, k) in oa_pixels():
            off = c - OA_W // 2   # 整数（四捨五入の偶数丸めで2列が同じマスに重なっていた）
            for v in range(vscale):
                yy = ytop - (r - 1) * vscale - v
                for depth in range(r_out, r_in - 1, -1):
                    x = int(round(cx + rx * off + nx * depth)); z = int(round(cz + rz * off + nz * depth))
                    b = cv.get(x, yy, z)
                    if b == 'minecraft:air': continue
                    if wall_ok is None or wall_ok(b): cv.put(x, yy, z, letters[k]); n += 1
                    break
    kit.covers['oa_logo'] += 1
    print('oa logo ring at', (cx, cz), 'cells', n)
    return n
