#!/usr/bin/env python3
"""OA Battle Royale 1.9.305: 地上（oa:br）を 400×400 で作り直す。
使い方: py -3 scripts/build_map_br.py <repo root> [--png 真上.png] [--seed N]

世界観：王都アルデンとその周辺。中央の城塞を囲んで、城下町・雪山と廃鉱山・風車の丘・鏡湖・大渓谷・古森・灰の村・水道橋。
- 近距離（町・城・坑道）、中距離（村・森）、遠距離（湖・渓谷・丘）の場所を分けて置く。
- 中央の城塞は上位チェストが多いが四方から攻められる（門4つ＋地下水路2本）。
- 見張り台・塔の上はだれでもはしごで上がれる。平らで登れない高所は作らない。
- 生成後に mapkit.validate でチェスト・開始地点の到達性を検査する。
区画の枠（preload/wait/release と削除）もここで書き直す（ほかのマップはこの枠を写す）。
"""
import sys, os, math, json
import numpy as np
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mapkit as mk
from mapkit import Canvas, HALF, N, OFF
from buildkit import Builder, M
from mapkit import passable

ROOT = sys.argv[1]
def arg(name, d=None): return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else d
SEED = int(arg('--seed', 20261205)); PNG = arg('--png')
HEAD = '# 生成: scripts/build_map_br.py（直接編集しない）'
rng = np.random.default_rng(SEED)
Y0, TOP = -24, 48
WL = -1   # 水面
cv = Canvas(Y0, TOP)

# ====================================================================== 地形の高さ
def smooth(scale, seed):
    r = np.random.default_rng(seed); k = N // scale + 3; a = r.random((k, k))
    xs = np.linspace(0, k - 3, N); i = xs.astype(int); f = xs - i
    f = f * f * (3 - 2 * f)
    return (a[i][:, i] * (1 - f)[:, None] * (1 - f)[None, :] + a[i + 1][:, i] * f[:, None] * (1 - f)[None, :]
            + a[i][:, i + 1] * (1 - f)[:, None] * f[None, :] + a[i + 1][:, i + 1] * f[:, None] * f[None, :])
X, Z = np.meshgrid(np.arange(-OFF, OFF + 1), np.arange(-OFF, OFF + 1), indexing='ij')
R = np.hypot(X, Z)
n1 = smooth(70, SEED + 1) * 2 - 1; n2 = smooth(28, SEED + 2) * 2 - 1; n3 = smooth(14, SEED + 3); n4 = smooth(40, SEED + 4)
Hf = 2.2 * n1 + 1.2 * n2
def blob(cx, cz, rad, amp, power=1.5):
    d = np.hypot(X - cx, Z - cz)
    return amp * np.clip(1 - d / rad, 0, 1) ** power
# 雪山（北東）：主峰と尾根
MTN = blob(140, -140, 80, 34, 1.4) * (0.8 + 0.4 * n3) + blob(170, -90, 40, 16) + blob(95, -170, 38, 14) + blob(175, -175, 40, 12)
Hf += MTN
# 南西の丘（古森）と南の丘
Hf += blob(-160, 160, 55, 9) + blob(-60, 100, 35, 3) + blob(160, 175, 30, 6)
# 外周の尾根（会場の端を自然な崖で囲む）
E = np.maximum(np.abs(X), np.abs(Z))
Hf += np.clip(E - 184, 0, None) * 1.5 * (0.8 + 0.4 * n3)
def flatten(cx, cz, rad, y, blend=14):
    global Hf
    d = np.hypot(X - cx, Z - cz)
    w = np.clip((d - rad) / blend, 0, 1)
    Hf = Hf * w + y * (1 - w)
# POI の土台
flatten(0, 0, 50, 6, 18)            # 城塞の丘
flatten(-122, -112, 48, 1, 14)      # 城下町
flatten(148, 22, 42, 1, 16)         # 風車の丘
flatten(-158, -4, 30, 0, 12)        # 灰の村
flatten(96, -98, 10, 4, 10)         # 廃鉱山の入口
flatten(0, -125, 6, 0, 8)
Hf = np.where(np.hypot(X, Z) < 50, 6, Hf)
WATER = np.zeros((N, N), bool)
# 鏡湖（南東）
LX, LZ, LR = 112, 128, 44
dl = np.hypot(X - LX, Z - LZ) / (LR * (0.9 + 0.2 * n4))
lake = dl < 1
Hf = np.where(lake, np.minimum(Hf, -1.5 - 6 * np.sqrt(np.clip(1 - dl, 0, 1))), Hf)
shore = (dl >= 1) & (dl < 1.25)
Hf = np.where(shore, np.minimum(Hf, 0 + (dl - 1) * 4), Hf)
# 湖の中の島
isl = np.hypot(X - (LX + 6), Z - (LZ - 4)) < 9
Hf = np.where(isl, 1, Hf)
WATER |= lake & ~isl
def seg_dist(px, pz, ax, az, bx, bz):
    vx, vz = bx - ax, bz - az; L2 = vx * vx + vz * vz
    t = np.clip(((px - ax) * vx + (pz - az) * vz) / L2, 0, 1)
    return np.hypot(px - (ax + vx * t), pz - (az + vz * t))
def poly_dist(pts):
    d = np.full((N, N), 1e9)
    for (a, b) in zip(pts, pts[1:]): d = np.minimum(d, seg_dist(X, Z, a[0], a[1], b[0], b[1]))
    return d
# 川（雪山のふもと → 湖）
RIVER = [(98, -150), (88, -110), (82, -60), (78, -10), (74, 35), (84, 80), (100, 104)]
dr = poly_dist(RIVER) + 1.2 * n2
riv = dr < 3.6
Hf = np.where(riv, np.minimum(Hf, -4), np.where(dr < 7, np.minimum(Hf, -1 + (dr - 3.6) * 0.9), Hf))
WATER |= riv
# 大渓谷（南）
CANYON = [(-88, 178), (-50, 160), (-10, 148), (30, 156), (62, 176)]
dc = poly_dist(CANYON) + 1.5 * n2
can = dc < 9
canf = np.clip((9 - dc) / 5, 0, 1)
Hf = np.where(can, np.minimum(Hf, Hf - 16 * canf), Hf)
Hf = np.where(dc < 4.5, -14, Hf)
H = np.round(Hf).astype(int)
H = np.clip(H, Y0 + 4, TOP - 12)
CANYON_MASK = can

# ====================================================================== 地形をボクセルへ
SNOWLINE = 20
top = np.full((N, N), cv.P('minecraft:grass_block'), np.uint16)
sub = np.full((N, N), cv.P('minecraft:dirt'), np.uint16)
stone = cv.P('minecraft:stone')
rn = rng.random((N, N))
mtn_mask = MTN > 6
top = np.where(mtn_mask & (H >= 10), np.where(rn < 0.7, cv.P('minecraft:stone'), cv.P('minecraft:andesite')), top)
top = np.where(mtn_mask & (H >= SNOWLINE), cv.P('minecraft:snow_block'), top)
sub = np.where(mtn_mask & (H >= 10), stone, sub)
top = np.where((E > 186) & (H > 6), np.where(rn < 0.5, cv.P('minecraft:stone'), cv.P('minecraft:mossy_cobblestone')), top)
sub = np.where((E > 186), stone, sub)
top = np.where(WATER | (shore & (H <= 1)), np.where(rn < 0.7, cv.P('minecraft:sand'), cv.P('minecraft:gravel')), top)
top = np.where(riv, cv.P('minecraft:gravel'), top)
forest = np.hypot(X + 135, Z - 115) < 62
top = np.where(forest & (rn < 0.35), cv.P('minecraft:podzol'), np.where(forest & (rn < 0.45), cv.P('minecraft:coarse_dirt'), top))
top = np.where(forest & (rn > 0.93), cv.P('minecraft:moss_block'), top)
# 渓谷の壁は地層
band_ids = [cv.P(f'minecraft:{b}') for b in ('stone', 'andesite', 'tuff', 'stone', 'granite', 'stone', 'calcite', 'deepslate')]
for iy in range(cv.ny):
    y = iy + Y0
    col = np.where(y <= H - 4, stone, np.where(y <= H - 1, sub, np.where(y == H, top, 0))).astype(np.uint16)
    if y <= -6: col = np.where((col == stone), cv.P('minecraft:deepslate') if y <= -12 else stone, col)
    cmask = CANYON_MASK & (y <= H) & (y > H - 4) & (y < 4)
    col = np.where(CANYON_MASK & (y <= H) & (y >= H - 1), np.where(H <= -12, cv.P('minecraft:gravel'), col), col)
    col = np.where(WATER & (y > H) & (y <= WL), cv.P('minecraft:water'), col)
    cv.g[:, :, iy] = col
# 渓谷の壁面（露出した所）に地層の色
for x in range(-HALF, HALF + 1):
    for z in range(-HALF, HALF + 1):
        if not CANYON_MASK[x + OFF, z + OFF]: continue
        h = H[x + OFF, z + OFF]
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            u, v = x + dx, z + dz
            if not cv.inb(u, v): continue
            hn = H[u + OFF, v + OFF]
            for y in range(h + 1, hn - 1):
                cv.put(u, y, v, cv.pal[band_ids[(y // 2 + 40) % len(band_ids)]])

B = Builder(cv, H, rng)
PLACES = []
def place(x, z, name): PLACES.append((x, z, name))

# ====================================================================== 中央：アルデン城塞
place(0, 0, 'アルデン城')
GY = 6
W_ = 36
S1, S2 = 'minecraft:stone_bricks', 'minecraft:polished_andesite'
def wmat(x, y, z):
    v = (x * 7 + y * 13 + z * 5) % 11
    return 'minecraft:mossy_stone_bricks' if v == 0 else 'minecraft:cracked_stone_bricks' if v == 1 else S1
# 中庭（石畳と十字の大通り）
for x in range(-W_ + 1, W_):
    for z in range(-W_ + 1, W_):
        b = 'minecraft:stone_bricks' if (x * 3 + z) % 7 else 'minecraft:andesite'
        if abs(x) <= 2 or abs(z) <= 2: b = 'minecraft:polished_andesite' if (x + z) % 2 else 'minecraft:smooth_stone'
        cv.put(x, GY, z, b)
cv.box(-W_, GY + 1, -W_, W_, GY + 30, W_, 'minecraft:air')
# 城壁（厚さ3、高さ9、上に通路と胸壁）
for x in range(-W_, W_ + 1):
    for z in range(-W_, W_ + 1):
        e = max(abs(x), abs(z))
        if e < W_ - 2: continue
        cv.box(x, GY - 3, z, x, GY, z, S1)
        for y in range(GY + 1, GY + 9): cv.put(x, y, z, wmat(x, y, z) if y != GY + 8 else 'minecraft:polished_andesite')
        if e == W_:
            cv.put(x, GY + 9, z, S1)
            if (x + z) % 2 == 0: cv.put(x, GY + 10, z, 'minecraft:stone_brick_wall')
        if e == W_ - 2: cv.put(x, GY + 9, z, 'minecraft:stone_brick_wall') if (x + z) % 4 == 0 else None
# 門（4方向。幅5・高さ6、門楼）
for (dx, dz) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
    for k in range(0, 3):
        for s in range(-2, 3):
            px, pz = (dx * (W_ - k), s) if dx else (s, dz * (W_ - k))
            cv.box(px, GY + 1, pz, px, GY + 6, pz, 'minecraft:air')
            cv.put(px, GY, pz, 'minecraft:polished_andesite')
    # 門のアーチ
    for s in (-2, 2):
        px, pz = (dx * W_, s) if dx else (s, dz * W_)
        cv.put(px, GY + 6, pz, 'minecraft:stone_brick_stairs[facing=' + ('south' if s < 0 else 'north') + ',half=top]' if dx else 'minecraft:stone_brick_stairs[facing=' + ('east' if s < 0 else 'west') + ',half=top]')
    # 門楼の小塔（はしごで城壁の上へ）
    for sgn in (-1, 1):
        tx, tz = (dx * (W_ - 1), sgn * 5) if dx else (sgn * 5, dz * (W_ - 1))
        B.round_tower(tx, tz, 2, 13, y=GY, top='crenel', door={(1, 0): 'w', (-1, 0): 'e', (0, 1): 'n', (0, -1): 's'}[(dx, dz)], chest_top=sgn == 1)
    # 旗
    bx, bz = (dx * (W_ + 1), 0) if dx else (0, dz * (W_ + 1))
    cv.box(bx, GY + 7, bz, bx, GY + 9, bz, 'minecraft:red_wool') if False else None
# 城壁の上へ上がる階段（内側の4か所）
for (sx_, sz_, ddx, ddz) in ((-20, -W_ + 3, 1, 0), (20, W_ - 3, -1, 0), (-W_ + 3, 20, 0, -1), (W_ - 3, -20, 0, 1)):
    for i in range(9):
        x, z = sx_ + ddx * i, sz_ + ddz * i
        for w in (0, 1):
            ox, oz = (0, w * (1 if sz_ < 0 else -1)) if ddz == 0 else (w * (1 if sx_ < 0 else -1), 0)
            if i < 8: cv.box(x + ox, GY + 1, z + oz, x + ox, GY + 1 + i, z + oz, S1)
# 角の大塔（円錐屋根、中に3階）
for (sx_, sz_) in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
    B.round_tower(sx_ * W_, sz_ * W_, 6, 20, y=GY, top='cone', roof='deepslate_tile', door='s' if sz_ < 0 else 'n', chest_top=True, floors_every=5)
    # 中庭から塔へ入る口
    for t in range(2, 9):
        for (ox, oz) in ((0, 0), (sx_, 0), (0, sz_)):
            px, pz = sx_ * (W_ - t) + ox, sz_ * (W_ - t) + oz
            cv.box(px, GY + 1, pz, px, GY + 3, pz, 'minecraft:air'); cv.put(px, GY, pz, S1)
    # 城壁の通路から塔の2階へ
    for (ox, oz) in ((-sx_ * 6, 0), (0, -sz_ * 6)):
        px, pz = sx_ * W_ + ox, sz_ * W_ + oz
        cv.box(px, GY + 9, pz, px, GY + 10, pz, 'minecraft:air')
# 天守（24×24、3階建て、四方に入口、中央に吹き抜けの階段）
K = 12
for x in range(-K, K + 1):
    for z in range(-K, K + 1):
        e = max(abs(x), abs(z))
        cv.put(x, GY, z, 'minecraft:polished_deepslate' if e == K else ('minecraft:red_carpet' if False else ('minecraft:dark_oak_planks' if (x + z) % 2 else 'minecraft:spruce_planks')))
        if e == K:
            for y in range(GY + 1, GY + 16):
                cv.put(x, y, z, 'minecraft:polished_deepslate' if (abs(x) == K and abs(z) == K) else ('minecraft:deepslate_bricks' if y % 5 == 1 else wmat(x, y, z)))
for f in (1, 2):
    fy = GY + 5 * f
    cv.box(-K + 1, fy, -K + 1, K - 1, fy, K - 1, 'minecraft:dark_oak_planks')
    # 吹き抜け（中央 5×5）と手すり
    cv.box(-2, fy, -2, 2, fy, 2, 'minecraft:air')
    for a in range(-3, 4):
        for c in range(-3, 4):
            if max(abs(a), abs(c)) == 3 and not (a == 3 and c in (-1, 0, 1)) : cv.put(a, fy + 1, c, 'minecraft:dark_oak_fence')
    for a in range(-K + 2, K - 1, 4):
        cv.put(a, fy - 1, -K + 1, 'minecraft:lantern[hanging=true]'); cv.put(a, fy - 1, K - 1, 'minecraft:lantern[hanging=true]')
# 階段（1→2階は西の壁ぞい、2→3階は東の壁ぞい。2列、上の床に穴）
for f, (sx_, dz_) in enumerate(((-K + 1, 1), (K - 2, -1))):
    base = GY + 5 * f
    for k in range(5):
        z = (2 + k) * dz_
        cv.box(sx_, base + 1, z, sx_ + 1, base + 1 + k, z, 'minecraft:polished_andesite')
        cv.box(sx_, base + 2 + k, z, sx_ + 1, base + 4 + k, z, 'minecraft:air')
# 入口（4方向、幅3）
for (dx, dz) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
    for s in (-1, 0, 1):
        px, pz = (dx * K, s) if dx else (s, dz * K)
        cv.box(px, GY + 1, pz, px, GY + 3, pz, 'minecraft:air')
# 窓（各階）
for f in range(3):
    for s in range(-K + 3, K - 2, 4):
        if abs(s) <= 1: continue
        for (px, pz) in ((s, -K), (s, K), (-K, s), (K, s)):
            cv.put(px, GY + 2 + 5 * f, pz, 'minecraft:iron_bars'); cv.put(px, GY + 3 + 5 * f, pz, 'minecraft:iron_bars')
# 屋根（2段ずつ上がる四角すい：ジャンプで登れない。平らな頂上を作らない）
for k in range(0, 8):
    r_ = K + 1 - k
    for a in range(-r_, r_ + 1):
        for c in range(-r_, r_ + 1):
            if max(abs(a), abs(c)) == r_:
                for yy in (GY + 16 + 2 * k, GY + 17 + 2 * k): cv.put(a, yy, c, 'minecraft:deepslate_tiles' if k % 3 else 'minecraft:polished_blackstone_bricks')
for k in range(0, 6):
    r_ = K - 7 - k
    if r_ < 0: break
    for a in range(-r_, r_ + 1):
        for c in range(-r_, r_ + 1):
            if max(abs(a), abs(c)) == r_: cv.put(a, GY + 32 + k, c, 'minecraft:deepslate_tiles')
cv.put(0, GY + 38, 0, 'minecraft:lightning_rod')
cv.box(-K + 1, GY + 15, -K + 1, K - 1, GY + 15, K - 1, 'minecraft:dark_oak_planks')
# 天守の中：玉座の間（1階）・書庫（2階）・宝物庫（3階）
for (a, c, f) in ((-9, -9, 'south'), (9, 9, 'north')): cv.chest(a, GY + 1, c, f, rich=True)
cv.chest(-9, GY + 11, 9, 'north', rich=True); cv.chest(9, GY + 11, -9, 'south', rich=True)
cv.chest(9, GY + 6, 9, 'north'); cv.chest(-9, GY + 6, -9, 'south')
for a in range(-10, 11, 2):
    cv.put(a, GY + 6, -11, 'minecraft:bookshelf'); cv.put(a, GY + 7, -11, 'minecraft:bookshelf')
    cv.put(a, GY + 6, 11, 'minecraft:bookshelf')
cv.box(-1, GY + 1, -10, 1, GY + 1, -9, 'minecraft:red_carpet'); cv.put(0, GY + 1, -11, 'minecraft:gold_block'); cv.put(0, GY + 2, -11, 'minecraft:dark_oak_stairs[facing=south]')
for (a, c) in ((-6, -6), (6, -6), (-6, 6), (6, 6)):
    cv.box(a, GY + 1, c, a, GY + 14, c, 'minecraft:polished_deepslate') if (a, c) not in () else None
cv.claim(-K - 1, -K - 1, K + 1, K + 1, 'keep')
# 中庭：井戸・屋台・兵舎・厩舎
for x in range(-W_ + 1, W_):
    for z in range(-W_ + 1, W_): H[x + OFF, z + OFF] = GY
for (x1, z1, x2, z2, d) in ((-31, -31, -19, -24, 's'), (19, 24, 31, 31, 'n'), (-31, 19, -24, 31, 'e'), (24, -31, 31, -19, 'w')):
    B.house(x1, z1, x2, z2, door=d, floors=1, style='stone', y=GY)
for (x, z, c) in ((-16, 6, 'red'), (-16, -6, 'blue'), (16, 6, 'yellow'), (16, -6, 'green')): B.stall(x, z, c)
for (x, z) in ((-20, 16), (20, -16)): B.well(x, z)
for (x, z) in ((-14, -20), (14, 20), (-24, 3), (24, -3)): B.barrel_stack(x, z, GY)
for (x, z) in ((-8, -18), (8, 18), (18, 9), (-18, -9)): B.lantern_post(x, z, GY)
cv.chest(-24, GY + 1, -14, 'east'); cv.chest(24, GY + 1, 14, 'west')
# 城壁の上のチェスト（通路の内側）
cv.chest(0, GY + 9, -W_ + 2, 'south') if False else None
# 門の外の道（丘の斜面をそのまま下る）
for (dx, dz) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
    for k in range(1, 24):
        for s_ in range(-2, 3):
            px, pz = (dx * (W_ + k), s_) if dx else (s_, dz * (W_ + k))
            h = B.h(px, pz)
            if 'grass' in cv.get(px, h, pz) or 'dirt' in cv.get(px, h, pz): cv.put(px, h, pz, 'minecraft:dirt_path')
# 地下水路（城の中庭 → 外の古井戸 2本）
def tunnel(path, y, entrances):
    cells = []
    for (a, b) in zip(path, path[1:]):
        L = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])))
        for i in range(L + 1):
            cells.append((round(a[0] + (b[0] - a[0]) * i / L), round(a[1] + (b[1] - a[1]) * i / L)))
    for (x, z) in cells: cv.box(x - 2, y - 1, z - 2, x + 2, y + 4, z + 2, 'minecraft:stone_bricks')
    for i, (x, z) in enumerate(cells):
        cv.box(x - 1, y, z - 1, x + 1, y + 3, z + 1, 'minecraft:air')
        cv.box(x - 1, y - 1, z - 1, x + 1, y - 1, z + 1, 'minecraft:mossy_stone_bricks' if (x + z) % 3 else 'minecraft:stone_bricks')
    for i, (x, z) in enumerate(cells):
        if i % 8 == 4: cv.put(x, y + 3, z, 'minecraft:lantern[hanging=true]')
    for (ex, ez, ey) in entrances:
        # 階段の縦穴（はしご）
        cv.box(ex - 2, y - 1, ez - 2, ex + 2, ey, ez + 2, 'minecraft:stone_bricks')
        cv.box(ex - 1, y, ez - 1, ex + 1, ey + 3, ez + 1, 'minecraft:air')
        cv.box(ex, y, ez - 1, ex, ey, ez - 1, 'minecraft:ladder[facing=south]')
        cv.box(ex - 1, y + 4, ez - 1, ex + 1, ey, ez + 1, 'minecraft:air')
        cv.box(ex, y, ez - 1, ex, ey, ez - 1, 'minecraft:ladder[facing=south]')
        for a in range(-2, 3):
            for c in range(-2, 3):
                if max(abs(a), abs(c)) == 2 and (a, c) != (0, -2): cv.put(ex + a, ey + 1, ez + c, 'minecraft:stone_brick_wall')
        cv.put(ex, ey + 1, ez - 2, 'minecraft:air'); cv.put(ex, ey + 2, ez - 2, 'minecraft:air')
    for (x, z) in cells:
        for a in range(-1, 2):
            for c in range(-1, 2):
                for yy in range(y, y + 3):
                    if 'ladder' not in cv.get(x + a, yy, z + c): cv.put(x + a, yy, z + c, 'minecraft:air')
TY = -8
tunnel([(-22, 10), (-50, 10), (-50, 40), (-88, 40)], TY, [(-22, 10, GY), (-88, 40, B.h(-88, 40))])
tunnel([(22, -10), (50, -10), (50, -55), (40, -78)], TY, [(22, -10, GY), (40, -78, B.h(40, -78))])
cv.chest(-50, TY, 41, 'west'); cv.chest(51, TY, -9, 'west'); cv.chest(-36, TY, 11, 'north'); cv.chest(51, TY, -40, 'west')
place(-88, 40, '西の古井戸'); place(40, -78, '北の古井戸')
cv.claim(-W_ - 4, -W_ - 4, W_ + 4, W_ + 4, 'citadel')

# ====================================================================== 道（城門から各地点へ）
ROADS = [[(0, -58), (-30, -75), (-80, -95), (-110, -105)],           # 北西：城下町
         [(0, -58), (5, -100), (0, -160)],                              # 北：水道橋の下
         [(58, 0), (100, 10), (125, 18)],                               # 東：風車の丘
         [(58, 0), (70, -40), (92, -88)],                               # 北東：廃鉱山
         [(0, 58), (30, 85), (70, 100)],                                # 南東：湖
         [(0, 58), (-10, 110), (-20, 138)],                             # 南：渓谷
         [(-58, 0), (-90, 50), (-118, 92)],                             # 南西：古森
         [(-58, 0), (-110, -3), (-140, -4)]]                            # 西：灰の村
road_cells = set()
for rd in ROADS:
    for (a, b) in zip(rd, rd[1:]):
        L = int(math.hypot(b[0] - a[0], b[1] - a[1]))
        for i in range(L + 1):
            x = a[0] + (b[0] - a[0]) * i / L; z = a[1] + (b[1] - a[1]) * i / L
            for u in range(-2, 3):
                for v in range(-2, 3):
                    px, pz = round(x + u * 0.7), round(z + v * 0.7)
                    if not cv.inb(px, pz) or max(abs(px), abs(pz)) <= W_ + 2: continue
                    h = B.h(px, pz)
                    if WATER[px + OFF, pz + OFF] or CANYON_MASK[px + OFF, pz + OFF]: continue
                    if 'grass' in cv.get(px, h, pz) or 'dirt' in cv.get(px, h, pz) or 'podzol' in cv.get(px, h, pz):
                        cv.put(px, h, pz, 'minecraft:dirt_path' if rng.random() < 0.8 else 'minecraft:coarse_dirt'); road_cells.add((px, pz))
                        if passable(cv.get(px, h + 1, pz)): cv.put(px, h + 1, pz, 'minecraft:air')
from mapkit import passable
# 川の橋（道と川が交わる所）
def bridge(ax, az, bx, bz, y, w=2, mat='spruce'):
    L = int(math.hypot(bx - ax, bz - az)); ux, uz = (bx - ax) / L, (bz - az) / L
    for i in range(L + 1):
        x, z = ax + ux * i, az + uz * i
        for s in range(-w, w + 1):
            px, pz = round(x - uz * s), round(z + ux * s)
            cv.put(px, y, pz, f'minecraft:{mat}_planks')
            cv.box(px, y + 1, pz, px, y + 3, pz, 'minecraft:air')
            if abs(s) == w: cv.put(px, y + 1, pz, f'minecraft:{mat}_fence')
        if i % 4 == 0:
            for s in (-w, w):
                px, pz = round(x - uz * s), round(z + ux * s)
                for yy in range(y - 1, y - 8, -1):
                    if cv.get(px, yy, pz) in ('minecraft:air', 'minecraft:water'): cv.put(px, yy, pz, f'minecraft:{mat}_log')
                    else: break
    for (px, pz) in ((round(ax), round(az)), (round(bx), round(bz))):
        for s in range(-w, w + 1): cv.box(px - round(uz * s), y + 1, pz + round(ux * s), px - round(uz * s), y + 1, pz + round(ux * s), 'minecraft:air')
bridge(68, -44, 96, -36, 1)     # 鉱山への道
bridge(64, 7, 92, 13, 1)        # 東の道
bridge(64, 72, 88, 92, 1)       # 湖への道
# 渓谷の橋（吊り橋 3本）
bridge(-20, 126, -12, 168, 0, w=1)
bridge(-60, 146, -66, 178, 2, w=1)
bridge(40, 140, 34, 176, 2, w=1, mat='dark_oak')
place(-16, 147, '大渓谷の吊り橋')

# ====================================================================== 北：水道橋
place(0, -125, '水道橋')
AQ_Y = 14
AZ1, AZ2 = -186, -42
for z in range(AZ1, AZ2 + 1):
    for x in range(-3, 4):
        cv.put(x, AQ_Y, z, 'minecraft:stone_bricks')
        cv.box(x, AQ_Y + 1, z, x, AQ_Y + 4, z, 'minecraft:air')
    cv.put(-3, AQ_Y + 1, z, 'minecraft:stone_bricks'); cv.put(3, AQ_Y + 1, z, 'minecraft:stone_bricks')
    cv.box(-1, AQ_Y, z, 1, AQ_Y, z, 'minecraft:water') if AZ1 + 2 < z < AZ2 - 2 else None
    cv.box(-1, AQ_Y - 1, z, 1, AQ_Y - 1, z, 'minecraft:stone_bricks')
    if (z - AZ1) % 10 == 0:
        h = B.h(0, z)
        for x in (-3, -2, 2, 3):
            cv.box(x, h - 2, z, x, AQ_Y - 1, z, 'minecraft:stone_bricks')
            cv.box(x, h - 2, z + 1, x, AQ_Y - 1, z + 1, 'minecraft:stone_bricks')
        cv.box(-1, h + 5 if h + 5 < AQ_Y - 2 else AQ_Y - 2, z, 1, AQ_Y - 2, z + 1, 'minecraft:stone_bricks')
    else:
        k = (z - AZ1) % 10
        arch = AQ_Y - 2 - int(3 * math.sin(math.pi * k / 10))
        cv.box(-3, arch, z, 3, AQ_Y - 2, z, 'minecraft:stone_bricks')
# 水道橋の上り口（北の端は尾根から、中ほどは塔のはしご）
B.round_tower(6, -110, 3, AQ_Y + 1, top='crenel', door='e', chest_top=True)
cv.box(4, AQ_Y + 1, -110, 3, AQ_Y + 1, -110, 'minecraft:air')
cv.box(3, AQ_Y + 1, -111, 3, AQ_Y + 2, -109, 'minecraft:air')
B.round_tower(-6, -150, 3, AQ_Y + 1, top='crenel', door='w', chest_top=True)
cv.box(-3, AQ_Y + 1, -151, -3, AQ_Y + 2, -149, 'minecraft:air')
cv.claim(-4, AZ1, 4, AZ2, 'aqueduct')
for z in range(AZ2 + 1, -W_):
    for x in range(-3, 4): cv.put(x, AQ_Y, z, 'minecraft:stone_bricks'); cv.box(x, AQ_Y + 1, z, x, AQ_Y + 3, z, 'minecraft:air')
    cv.put(-3, AQ_Y + 1, z, 'minecraft:stone_brick_wall'); cv.put(3, AQ_Y + 1, z, 'minecraft:stone_brick_wall')
for z in range(-W_, -W_ + 3):
    for x in range(-3, 4): cv.box(x, GY + 9, z, x, GY + 10, z, 'minecraft:air')

# ====================================================================== 北西：城下町リーヴェル
TX, TZ = -122, -112
place(TX, TZ, '城下町リーヴェル')
# 石畳の広場と通り
for x in range(TX - 46, TX + 47):
    for z in range(TZ - 46, TZ + 47):
        if not cv.inb(x, z): continue
        if (abs(x - TX) <= 9 and abs(z - TZ) <= 9) or abs(x - TX) <= 2 or abs(z - TZ) <= 2 or abs(x - (TX - 24)) <= 1 or abs(x - (TX + 24)) <= 1 or abs(z - (TZ + 24)) <= 1 or abs(z - (TZ - 24)) <= 1:
            if max(abs(x - TX), abs(z - TZ)) > 44: continue
            h = B.h(x, z)
            cv.put(x, h, z, ['minecraft:cobblestone', 'minecraft:stone_bricks', 'minecraft:andesite', 'minecraft:gravel'][int(rng.integers(0, 4))] if not (abs(x - TX) <= 9 and abs(z - TZ) <= 9) else ('minecraft:polished_andesite' if (x + z) % 2 else 'minecraft:stone_bricks'))
            cv.box(x, h + 1, z, x, h + 3, z, 'minecraft:air')
# 噴水
fy = B.h(TX, TZ)
for a in range(-3, 4):
    for c in range(-3, 4):
        d = max(abs(a), abs(c))
        if d == 3: cv.put(TX + a, fy + 1, TZ + c, 'minecraft:stone_brick_slab[type=bottom]')
        elif d <= 2: cv.put(TX + a, fy, TZ + c, 'minecraft:water')
cv.box(TX, fy, TZ, TX, fy + 3, TZ, 'minecraft:chiseled_stone_bricks'); cv.put(TX, fy + 4, TZ, 'minecraft:water')
cv.claim(TX - 3, TZ - 3, TX + 3, TZ + 3, 'fountain')
for (a, c, col) in ((-7, -6, 'red'), (7, 6, 'orange'), (-7, 6, 'light_blue'), (7, -6, 'lime')): B.stall(TX + a, TZ + c, col)
# 教会（鐘楼が町の目印）
CX_, CZ_ = TX + 12, TZ - 34
B.house(CX_ - 6, CZ_ - 9, CX_ + 6, CZ_ + 9, door='s', floors=2, style='stone', rich=True)
B.round_tower(CX_, CZ_ + 13, 4, 22, top='cone', roof='deepslate_tile', door='s', chest_top=True) if False else None
bt_y = B.h(CX_, CZ_ - 13)
for a in range(-3, 4):
    for c in range(-3, 4):
        e = max(abs(a), abs(c))
        cv.box(CX_ + a, bt_y - 2, CZ_ - 13 + c, CX_ + a, bt_y, CZ_ - 13 + c, 'minecraft:stone_bricks')
        if e == 3:
            for y in range(bt_y + 1, bt_y + 24): cv.put(CX_ + a, y, CZ_ - 13 + c, 'minecraft:stone_bricks' if (y - bt_y) % 6 else 'minecraft:polished_andesite')
        else: cv.box(CX_ + a, bt_y + 1, CZ_ - 13 + c, CX_ + a, bt_y + 23, CZ_ - 13 + c, 'minecraft:air')
for y in (bt_y + 20, bt_y + 21):
    for (a, c) in ((0, -3), (0, 3), (-3, 0), (3, 0)): cv.put(CX_ + a, y, CZ_ - 13 + c, 'minecraft:air')
cv.box(CX_ - 2, bt_y + 19, CZ_ - 15, CX_ + 2, bt_y + 19, CZ_ - 11, 'minecraft:spruce_planks')
cv.box(CX_ - 2, bt_y + 1, CZ_ - 11, CX_ - 2, bt_y + 19, CZ_ - 11, 'minecraft:ladder[facing=north]')
cv.box(CX_ - 3, bt_y + 1, CZ_ - 13, CX_ - 3, bt_y + 2, CZ_ - 13, 'minecraft:air')
cv.put(CX_, bt_y + 22, CZ_ - 13, 'minecraft:bell[attachment=ceiling,facing=north]')
cv.box(CX_ - 2, bt_y + 23, CZ_ - 15, CX_ + 2, bt_y + 23, CZ_ - 11, 'minecraft:stone_bricks')
for k in range(0, 9):
    r_ = 3 - k // 3
    if r_ < 0: break
    for a in range(-r_, r_ + 1):
        for c in range(-r_, r_ + 1):
            if max(abs(a), abs(c)) == r_: cv.put(CX_ + a, bt_y + 24 + k, CZ_ - 13 + c, 'minecraft:deepslate_tiles')
cv.put(CX_, bt_y + 33, CZ_ - 13, 'minecraft:lightning_rod')
cv.chest(CX_ + 1, bt_y + 20, CZ_ - 14, 'south')
cv.claim(CX_ - 4, CZ_ - 17, CX_ + 4, CZ_ - 9, 'belfry')
place(CX_, CZ_ - 13, '鐘楼')
# 家々（区画ごと）
blocks = []
for bx in (-36, -12, 12, 36):
    for bz in (-36, -12, 12, 36):
        blocks.append((TX + bx, TZ + bz))
styles = ['timber', 'timber', 'timber', 'stone', 'farm']
for (bx, bz) in blocks:
    if abs(bx - CX_) < 14 and abs(bz - CZ_) < 22: continue
    # 1区画に家2〜3軒
    lots = [(-9, -9, -1, -2), (1, -9, 9, -2), (-9, 2, -1, 9), (1, 2, 9, 9)]
    rng.shuffle(lots)
    for (a1, c1, a2, c2) in lots[:int(rng.integers(2, 4))]:
        x1, z1, x2, z2 = bx + a1, bz + c1, bx + a2 - int(rng.integers(0, 2)), bz + c2 - int(rng.integers(0, 2))
        if not cv.free(x1, z1, x2, z2, 1): continue
        if max(abs(x1), abs(z1), abs(x2), abs(z2)) > 186: continue
        door = 'n' if c1 < 0 and abs(bz - TZ) < 30 and bz > TZ else ('s' if c1 > 0 else 'n')
        door = ['n', 's', 'e', 'w'][int(np.argmin([abs(z1 - (TZ - 24 if bz < TZ else TZ + 24)), abs(z2 - (TZ - 24 if bz < TZ else TZ + 24)), 99, 99]))]
        B.house(x1, z1, x2, z2, door=door, floors=int(rng.integers(1, 3)), style=styles[int(rng.integers(0, len(styles)))])
# 宿屋（大きい、3つの入口）
B.house(TX - 20, TZ + 4, TX - 11, TZ + 18, door='e', floors=2, style='timber')
for (a, c) in ((-30, -30), (30, 30), (-30, 30), (30, -30), (0, 40), (40, 0)): B.lantern_post(TX + a, TZ + c)
for _ in range(14):
    a, c = int(rng.integers(-40, 41)), int(rng.integers(-40, 41))
    if cv.free(TX + a - 1, TZ + c - 1, TX + a + 2, TZ + c + 2): B.barrel_stack(TX + a, TZ + c); cv.claim(TX + a - 1, TZ + c - 1, TX + a + 2, TZ + c + 2, 'crate')
# 町の外壁（崩れた石垣、入口が多い）
for x in range(TX - 46, TX + 47):
    for z in (TZ - 46, TZ + 46):
        if abs(x - TX) <= 4 or abs(x - TX - 24) <= 2 or abs(x - TX + 24) <= 2 or rng.random() < 0.18 or not cv.inb(x, z): continue
        if max(abs(x), abs(z)) > 185: continue
        h = B.h(x, z)
        for k in range(1, 3 + int(rng.random() < 0.6)): cv.put(x, h + k, z, 'minecraft:cobblestone' if rng.random() < 0.7 else 'minecraft:mossy_cobblestone')
for z in range(TZ - 46, TZ + 47):
    for x in (TX - 46, TX + 46):
        if abs(z - TZ) <= 4 or abs(z - TZ - 24) <= 2 or abs(z - TZ + 24) <= 2 or rng.random() < 0.18 or not cv.inb(x, z): continue
        if max(abs(x), abs(z)) > 185: continue
        h = B.h(x, z)
        for k in range(1, 3 + int(rng.random() < 0.6)): cv.put(x, h + k, z, 'minecraft:cobblestone' if rng.random() < 0.7 else 'minecraft:mossy_cobblestone')
cv.claim(TX - 47, TZ - 47, TX + 47, TZ + 47, 'town')

# ====================================================================== 北東：霜牙山と廃鉱山
place(140, -140, '霜牙山'); place(96, -98, '廃鉱山')
MX, MZ = 96, -98
my = B.h(MX, MZ)
# 入口の小屋と線路
B.house(MX - 14, MZ + 2, MX - 7, MZ + 9, door='e', floors=1, style='farm')
def mine_tunnel(pts, y, w=1, hgt=3):
    cells = []
    for (a, b) in zip(pts, pts[1:]):
        L = int(max(abs(b[0] - a[0]), abs(b[1] - a[1])))
        for i in range(L + 1):
            x = round(a[0] + (b[0] - a[0]) * i / L); z = round(a[1] + (b[1] - a[1]) * i / L)
            cv.box(x - w, y, z - w, x + w, y + hgt - 1, z + w, 'minecraft:air')
            cv.box(x - w, y - 1, z - w, x + w, y - 1, z + w, 'minecraft:stone')
            # 山の外に出たら天井を付けない
            cells.append((x, z))
    for i, (x, z) in enumerate(cells):
        if i % 5 == 0:
            for (a, c) in ((-w - 0, 0),):
                pass
            # 支柱
            ax_ = 'x'
            for s in (-w, w):
                if passable(cv.get(x + s, y, z)) and passable(cv.get(x, y, z + s)):
                    pass
            cv.put(x, y + hgt - 1, z, 'minecraft:lantern[hanging=true]') if i % 10 == 0 else None
        if i % 2 == 0 and passable(cv.get(x, y, z)): cv.put(x, y, z, 'minecraft:rail')
    return cells
c1 = mine_tunnel([(MX, MZ), (MX + 14, MZ - 14), (MX + 30, MZ - 18), (MX + 40, MZ - 34)], my + 1)
c2 = mine_tunnel([(MX + 14, MZ - 14), (MX + 10, MZ - 34), (MX + 22, MZ - 50)], my + 1)
c3 = mine_tunnel([(MX + 30, MZ - 18), (MX + 52, MZ - 8), (MX + 62, MZ + 8)], my + 1)
# 大空洞（中心）
RX, RZ = MX + 40, MZ - 40
for a in range(-9, 10):
    for c in range(-9, 10):
        if a * a + c * c <= 81 + rng.random() * 10:
            cv.box(RX + a, my + 1, RZ + c, RX + a, my + 9 - (a * a + c * c) // 20, RZ + c, 'minecraft:air')
            cv.put(RX + a, my, RZ + c, 'minecraft:deepslate' if rng.random() < 0.5 else 'minecraft:stone')
cv.chest(RX, my + 1, RZ - 7, 'south', rich=True); cv.chest(RX + 6, my + 1, RZ + 3, 'west', rich=True)
cv.chest(MX + 22, my + 1, MZ - 49, 'south'); cv.chest(MX + 62, my + 1, MZ + 7, 'west'); cv.chest(MX + 10, my + 1, MZ - 33, 'east')
for (a, c) in ((-4, -4), (4, 4), (-4, 4), (4, -4)): cv.box(RX + a, my + 1, RZ + c, RX + a, my + 6, RZ + c, 'minecraft:spruce_log')
cv.put(RX, my + 7, RZ, 'minecraft:lantern[hanging=true]')
place(RX, RZ, '鉱山の大空洞')
mine_cells = set(c1 + c2 + c3)
# 山の見晴らし台（つづら折りの道で上がる）
LK = (150, -122)
ly = B.h(*LK)
B.watchtower(LK[0], LK[1], hgt=5, rich=False)
place(LK[0], LK[1], '雪山の見晴らし台')
for x, z in ((128, -60), (170, -60), (120, -175)): pass

# ====================================================================== 東：風車の丘ミルベル
FX, FZ = 148, 22
place(FX, FZ, '風車の丘ミルベル')
for (a, c, f) in ((-18, -22, 's'), (16, -18, 'w'), (2, 26, 'n')):
    B.windmill(FX + a, FZ + c, face=f)
B.house(FX - 26, FZ + 4, FX - 12, FZ + 15, door='e', floors=2, style='barn')
B.house(FX + 18, FZ + 6, FX + 30, FZ + 16, door='w', floors=1, style='farm')
B.house(FX - 4, FZ - 6, FX + 4, FZ + 2, door='s', floors=2, style='farm')
# 畑（作物の列と水路）
def field(x1, z1, x2, z2, crop):
    y = B.h((x1 + x2) // 2, (z1 + z2) // 2)
    if not cv.free(x1, z1, x2, z2): return
    B.level(x1, z1, x2, z2, y, margin=1)
    for x in range(x1, x2 + 1):
        for z in range(z1, z2 + 1):
            if (z - z1) % 5 == 2: cv.put(x, y, z, 'minecraft:water')
            else:
                cv.put(x, y, z, 'minecraft:farmland[moisture=7]'); cv.put(x, y + 1, z, crop)
    for x in range(x1 - 1, x2 + 2):
        for z in (z1 - 1, z2 + 1):
            if (x - x1) % 6 and rng.random() < 0.85: cv.put(x, B.h(x, z) + 1, z, 'minecraft:oak_fence')
    cv.claim(x1, z1, x2, z2, 'field')
field(FX - 30, FZ - 14, FX - 12, FZ - 2, 'minecraft:wheat[age=7]')
field(FX + 8, FZ - 34, FX + 26, FZ - 24, 'minecraft:carrots[age=7]')
field(FX - 34, FZ + 22, FX - 16, FZ + 34, 'minecraft:potatoes[age=7]')
field(FX + 10, FZ + 24, FX + 26, FZ + 36, 'minecraft:wheat[age=7]')
for _ in range(16):
    a, c = int(rng.integers(-36, 37)), int(rng.integers(-36, 37))
    x, z = FX + a, FZ + c
    if cv.free(x - 1, z - 1, x + 1, z + 1, 1):
        y = B.h(x, z)
        for k in range(int(rng.integers(1, 3))): cv.put(x, y + 1 + k, z, 'minecraft:hay_block[axis=y]')
        cv.put(x + 1, y + 1, z, 'minecraft:hay_block[axis=x]'); cv.claim(x - 1, z - 1, x + 1, z + 1, 'hay')
for (a, c) in ((-6, -10), (10, 10)):
    x, z = FX + a, FZ + c; y = B.h(x, z)
    cv.box(x, y + 1, z, x, y + 2, z, 'minecraft:oak_fence'); cv.put(x, y + 3, z, 'minecraft:carved_pumpkin[facing=south]')
    cv.put(x - 1, y + 2, z, 'minecraft:hay_block[axis=x]'); cv.put(x + 1, y + 2, z, 'minecraft:hay_block[axis=x]')
cv.chest(FX + 1, B.h(FX + 1, FZ - 12) + 1, FZ - 12, 'south')
cv.claim(FX - 38, FZ - 38, FX + 38, FZ + 38, 'farm')

# ====================================================================== 南東：鏡湖
place(LX, LZ, '鏡湖')
IX, IZ = LX + 6, LZ - 4
B.round_tower(IX, IZ, 4, 16, y=1, wall='stone_bricks', wall2='mossy_stone_bricks', top='crenel', door='w', chest_top=True, rich=True)
place(IX, IZ, '湖の塔')
# 桟橋（岸から島へ）
for i in range(0, 70):
    x = LX - 60 + i; z = LZ - 4
    if x > IX - 3: break
    if not WATER[x + OFF, z + OFF] and B.h(x, z) >= 0 and x < LX - 20: continue
    for s in (-1, 0, 1): cv.put(x, 0, z + s, 'minecraft:spruce_planks'); cv.box(x, 1, z + s, x, 3, z + s, 'minecraft:air')
    if i % 4 == 0:
        for s in (-2, 2): cv.box(x, -6, z + s, x, 1, z + s, 'minecraft:spruce_log')
# 舟小屋・漁師の小屋
for (x1, z1, x2, z2, d) in ((LX - 50, LZ - 22, LX - 43, LZ - 15, 'e'), (LX - 18, LZ + 44, LX - 11, LZ + 51, 'n'), (LX + 30, LZ - 52, LX + 38, LZ - 45, 's')):
    if cv.free(x1, z1, x2, z2, 1): B.house(x1, z1, x2, z2, door=d, floors=1, style='farm')
cv.claim(LX - 60, LZ - 6, IX - 5, LZ - 2, 'pier')

# ====================================================================== 南：大渓谷（谷底に上位チェスト、はしごで出入り）
place(0, 152, '大渓谷')
for (x, z, rich) in ((-48, 160, True), (12, 150, False), (50, 168, True), (-80, 176, False), (30, 156, False)):
    h = B.h(x, z)
    if h > -10: continue
    cv.chest(x, h + 1, z, 'north', rich=rich)
    # 谷底の野営地
    for (a, c) in ((2, 1), (-2, 1)): cv.put(x + a, h + 1, z + c, 'minecraft:barrel[facing=up]')
    cv.put(x, h + 1, z + 2, 'minecraft:campfire[lit=false]')
# はしご（谷の両側）：谷底の壁ぎわに板の柱とはしご、上で縁へ渡す
def canyon_ladder(x, zc, dz):
    hf = B.h(x, zc); zl = zc
    while B.h(x, zl + dz) <= hf + 1 and abs(zl - zc) < 10: zl += dz
    zb = zl + dz
    hr = max(B.h(x, zb + dz * k) for k in range(0, 12))
    for y in range(hf + 1, hr + 1):
        if passable(cv.get(x, y, zb)): cv.put(x, y, zb, 'minecraft:spruce_planks')
        cv.put(x, y, zl, f'minecraft:ladder[facing={"north" if dz > 0 else "south"}]')
    cv.put(x, hr + 1, zl, f'minecraft:ladder[facing={"north" if dz > 0 else "south"}]')
    cv.box(x, hr + 2, zl, x, hr + 3, zl, 'minecraft:air')
    k = 1
    while B.h(x, zb + dz * k) < hr and k < 12:
        cv.put(x, hr, zb + dz * k, 'minecraft:spruce_planks'); cv.box(x, hr + 1, zb + dz * k, x, hr + 2, zb + dz * k, 'minecraft:air'); k += 1
    cv.box(x, hr + 1, zb, x, hr + 2, zb, 'minecraft:air')
for (x, zc) in ((-30, 152), (20, 154), (-70, 170), (46, 166), (-50, 160), (0, 150)):
    if B.h(x, zc) > -10:
        # 谷の中心を探す
        best = min(range(zc - 10, zc + 11), key=lambda z: B.h(x, z)); zc = best
    canyon_ladder(x, zc, -1); canyon_ladder(x + 3, zc, 1)
# ====================================================================== 南西：古森と遺跡
FOX, FOZ = -135, 115
place(FOX, FOZ, '古森'); place(FOX - 8, FOZ + 22, '森の遺跡')
SX_, SZ_ = FOX - 8, FOZ + 22
sy = B.h(SX_, SZ_)
B.level(SX_ - 12, SZ_ - 12, SX_ + 12, SZ_ + 12, sy, top='minecraft:moss_block', margin=3)
for k in range(10):
    a = k * math.tau / 10; x, z = SX_ + round(math.cos(a) * 10), SZ_ + round(math.sin(a) * 10)
    hh = [7, 3, 6, 7, 2, 7, 5, 7, 4, 6][k]
    cv.box(x, sy + 1, z, x, sy + hh, z, 'minecraft:mossy_stone_bricks')
    cv.put(x, sy + 1, z, 'minecraft:chiseled_stone_bricks')
    if hh == 7:
        b = (k + 1) % 10; a2 = b * math.tau / 10
        nx, nz = SX_ + round(math.cos(a2) * 10), SZ_ + round(math.sin(a2) * 10)
        if [7, 3, 6, 7, 2, 7, 5, 7, 4, 6][b] == 7:
            L = max(abs(nx - x), abs(nz - z))
            for i in range(L + 1): cv.put(round(x + (nx - x) * i / L), sy + 8, round(z + (nz - z) * i / L), 'minecraft:mossy_stone_brick_slab[type=bottom]')
for a in range(-3, 4):
    for c in range(-3, 4):
        if max(abs(a), abs(c)) <= 3: cv.put(SX_ + a, sy, SZ_ + c, 'minecraft:mossy_stone_bricks' if (a + c) % 2 else 'minecraft:stone_bricks')
cv.box(SX_ - 1, sy + 1, SZ_ - 1, SX_ + 1, sy + 1, SZ_ + 1, 'minecraft:mossy_stone_brick_slab[type=bottom]')
cv.chest(SX_, sy + 2, SZ_, 'north', rich=True)
for (a, c) in ((-2, 0), (2, 0), (0, -2), (0, 2)): cv.put(SX_ + a, sy + 1, SZ_ + c, 'minecraft:moss_carpet')
cv.claim(SX_ - 12, SZ_ - 12, SX_ + 12, SZ_ + 12, 'shrine')
# 木こりの小屋・ツリーハウス代わりの見張り台
B.house(FOX + 18, FOZ - 18, FOX + 26, FOZ - 10, door='n', floors=1, style='snow')
B.watchtower(FOX - 30, FOZ - 10, hgt=9)

# ====================================================================== 西：灰の村（廃村）
VX, VZ = -158, -4
place(VX, VZ, '灰の村')
for (a, c, w, d, dr) in ((-14, -14, 7, 6, 's'), (2, -18, 8, 7, 's'), (14, -6, 6, 8, 'w'), (-18, 2, 7, 7, 'e'), (4, 8, 8, 6, 'n'), (-6, 16, 7, 6, 'n'), (14, 14, 6, 6, 'w')):
    x1, z1 = VX + a, VZ + c
    if max(abs(x1), abs(z1), abs(x1 + w), abs(z1 + d)) > 185: continue
    if cv.free(x1, z1, x1 + w, z1 + d, 1): B.house(x1, z1, x1 + w, z1 + d, door=dr, floors=1 if rng.random() < 0.6 else 2, style='burnt', ruined=0.35)
B.well(VX, VZ - 2, ruined=True)
for (a, c, ax) in ((8, 0, 'x'), (-10, 10, 'z'), (0, -26, 'x')):
    if cv.free(VX + a - 1, VZ + c - 1, VX + a + 4, VZ + c + 4): B.cart(VX + a, VZ + c, ax); cv.claim(VX + a - 1, VZ + c - 1, VX + a + 4, VZ + c + 4, 'cart')
cv.claim(VX - 26, VZ - 26, VX + 26, VZ + 26, 'village')

# ====================================================================== 小さな地点（見張り台・野営地・物資置き場）
small = [(-60, -40, 'watch'), (60, 120, 'watch'), (-70, -160, 'watch'), (175, 100, 'watch'), (-180, 60, 'watch'),
         (60, -140, 'camp'), (-100, 160, 'camp'), (120, -40, 'camp'), (-40, 75, 'camp'), (160, 160, 'camp'), (-170, -120, 'camp'),
         (-90, -40, 'cache'), (90, 60, 'cache'), (-30, -105, 'cache'), (115, 70, 'cache'), (-110, 45, 'cache'), (45, -110, 'cache'), (-30, 128, 'cache'),
         (150, -20, 'ruin'), (-40, -175, 'ruin'), (-175, 150, 'ruin'), (60, -175, 'ruin')]
names = {'watch': '見張り台', 'camp': '野営地', 'cache': '物資置き場', 'ruin': '崩れた砦'}
for (x, z, kind) in small:
    if WATER[x + OFF, z + OFF] or CANYON_MASK[x + OFF, z + OFF]:
        continue
    if not cv.free(x - 6, z - 6, x + 6, z + 6): continue
    if kind == 'watch':
        B.watchtower(x, z, hgt=7 + int(rng.integers(0, 3)))
    elif kind == 'camp':
        cols = ['white', 'brown', 'green', 'gray']
        B.tent(x - 3, z, cols[int(rng.integers(0, 4))]); B.tent(x + 3, z + 2, cols[int(rng.integers(0, 4))])
        y = B.h(x, z - 4); cv.put(x, y + 1, z - 4, 'minecraft:campfire[lit=false]')
        cv.chest(x - 3, B.h(x - 3, z) + 1, z, 'south')
        B.barrel_stack(x + 4, z - 4); cv.claim(x - 6, z - 6, x + 6, z + 6, 'camp')
    elif kind == 'cache':
        y = B.h(x, z); B.level(x - 3, z - 3, x + 3, z + 3, y, margin=2)
        for (a, c) in ((-2, -2), (2, 1), (-1, 2)): B.barrel_stack(x + a, z + c, y)
        cv.chest(x + 1, y + 1, z - 1, 'north'); cv.claim(x - 4, z - 4, x + 4, z + 4, 'cache')
    elif kind == 'ruin':
        y = B.h(x, z); B.level(x - 6, z - 6, x + 6, z + 6, y, margin=2)
        for a in range(-6, 7):
            for c in range(-6, 7):
                if max(abs(a), abs(c)) == 6 and not (min(abs(a), abs(c)) <= 1):
                    hh = int(rng.integers(1, 6)) if rng.random() < 0.8 else 0
                    for k in range(hh): cv.put(x + a, y + 1 + k, z + c, 'minecraft:cobblestone' if rng.random() < 0.6 else 'minecraft:mossy_stone_bricks')
        cv.chest(x, y + 1, z, 'north', rich=False); cv.claim(x - 7, z - 7, x + 7, z + 7, 'ruin')
    place(x, z, names[kind])

# ====================================================================== 中規模の地点
# 石切り場（北西の奥）：段々の採石穴、鉱石が多い、出入り口は斜路と階段
QX, QZ = -55, -150
place(QX, QZ, '石切り場')
qy = B.h(QX, QZ)
for a_ in range(-16, 17):
    for c_ in range(-12, 13):
        x, z = QX + a_, QZ + c_
        e = max(abs(a_) / 16, abs(c_) / 12)
        if e > 1: continue
        depth = int(10 * (1 - e) ** 0.6)
        d = qy - depth
        d = qy - (depth // 3) * 3   # 3段ずつの段々
        if d < B.h(x, z):
            cv.box(x, d + 1, z, x, B.h(x, z) + 6, z, 'minecraft:air')
            cv.put(x, d, z, 'minecraft:stone' if rng.random() < 0.7 else 'minecraft:andesite')
            for yy in range(d - 3, d): cv.put(x, yy, z, 'minecraft:stone')
            H[x + OFF, z + OFF] = d
# 段をつなぐ斜路（南側）
for k in range(0, 14):
    x, z = QX - 6 + k, QZ + 9 - (k * 9) // 13
    t = qy - (k * 9) // 13
    for w_ in (0, 1, 2):
        cv.box(x, t - 3, z + w_, x, t, z + w_, 'minecraft:cobblestone'); cv.box(x, t + 1, z + w_, x, t + 4, z + w_, 'minecraft:air'); H[x + OFF, z + w_ + OFF] = t
for (a_, c_) in ((-10, -6), (8, -7), (12, 4), (-12, 5), (0, 0)):
    x, z = QX + a_, QZ + c_; y_ = B.h(x, z)
    if rng.random() < 0.7: B.barrel_stack(x, z)
cv.chest(QX, B.h(QX, QZ) + 1, QZ, 'north', rich=True)
cv.chest(QX + 10, B.h(QX + 10, QZ + 2) + 1, QZ + 2, 'west')
# クレーン（木の腕）
cx_, cz_ = QX + 17, QZ - 4; cy_ = B.h(cx_, cz_)
cv.box(cx_, cy_ + 1, cz_, cx_, cy_ + 9, cz_, 'minecraft:spruce_log')
for k in range(1, 8): cv.put(cx_ - k, cy_ + 9, cz_, 'minecraft:spruce_fence')
cv.box(cx_ - 7, cy_ + 5, cz_, cx_ - 7, cy_ + 8, cz_, 'minecraft:iron_chain[axis=y]')
cv.claim(QX - 18, QZ - 14, QX + 18, QZ + 14, 'quarry')

# 墓地と礼拝堂（南西寄り）
GX_, GZ_ = -72, 74
place(GX_, GZ_, '墓地と礼拝堂')
gy_ = B.h(GX_, GZ_)
B.level(GX_ - 16, GZ_ - 12, GX_ + 16, GZ_ + 12, gy_, margin=3)
B.house(GX_ + 4, GZ_ - 7, GX_ + 14, GZ_ + 5, door='w', floors=1, style='stone', rich=False)
for a_ in range(-14, 1, 3):
    for c_ in range(-9, 10, 3):
        if rng.random() < 0.8:
            cv.put(GX_ + a_, gy_ + 1, GZ_ + c_, ['minecraft:cobblestone_wall', 'minecraft:mossy_cobblestone_wall', 'minecraft:stone_brick_wall'][int(rng.integers(0, 3))])
            if rng.random() < 0.4: cv.put(GX_ + a_, gy_ + 2, GZ_ + c_, 'minecraft:stone_button[face=floor,facing=north]')
for a_ in range(-16, 17):
    for c_ in (-12, 12):
        if abs(a_) > 2 and rng.random() < 0.85: cv.put(GX_ + a_, gy_ + 1, GZ_ + c_, 'minecraft:iron_bars')
for c_ in range(-12, 13):
    if abs(c_) > 2 and rng.random() < 0.85: cv.put(GX_ - 16, gy_ + 1, GZ_ + c_, 'minecraft:iron_bars')
B.tree(GX_ - 8, GZ_ - 4, 'dark'); B.tree(GX_ - 3, GZ_ + 7, 'spruce')
cv.chest(GX_ - 6, gy_ + 1, GZ_ + 1, 'east')
cv.claim(GX_ - 17, GZ_ - 13, GX_ + 17, GZ_ + 13, 'graveyard')

# 古戦場（西）：壊れた攻城塔・投石機・塹壕と土嚢
BX_, BZ_ = -100, -58
place(BX_, BZ_, '古戦場')
by_ = B.h(BX_, BZ_)
B.level(BX_ - 22, BZ_ - 16, BX_ + 22, BZ_ + 16, by_, margin=4)
for (z0, a0, a1) in ((BZ_ - 8, -18, 18), (BZ_ + 8, -18, 18)):
    for x in range(BX_ + a0, BX_ + a1 + 1):
        if (x - BX_) % 9 == 0: continue   # 塹壕の切れ目（行き来できる）
        for w_ in (0, 1):
            cv.box(x, by_ - 1, z0 + w_, x, by_, z0 + w_, 'minecraft:air'); cv.put(x, by_ - 2, z0 + w_, 'minecraft:coarse_dirt')
        cv.put(x, by_ + 1, z0 - 1, 'minecraft:mud_bricks' if rng.random() < 0.5 else 'minecraft:packed_mud')
        if rng.random() < 0.3: cv.put(x, by_ + 2, z0 - 1, 'minecraft:spruce_fence')
for (x, z) in ((BX_ - 12, BZ_), (BX_ + 12, BZ_ - 1)):
    # 壊れた攻城塔（はしごで上へ、上は低い手すり）
    cv.box(x - 2, by_ + 1, z - 2, x + 2, by_ + 1, z + 2, 'minecraft:spruce_planks')
    for (a_, c_) in ((-2, -2), (2, -2), (-2, 2), (2, 2)): cv.box(x + a_, by_ + 2, z + c_, x + a_, by_ + 8 - (2 if a_ > 0 else 0), z + c_, 'minecraft:stripped_spruce_log')
    cv.box(x - 2, by_ + 6, z - 2, x + 2, by_ + 6, z + 2, 'minecraft:spruce_planks'); cv.box(x + 1, by_ + 6, z + 1, x + 2, by_ + 6, z + 2, 'minecraft:air')
    cv.box(x, by_ + 2, z - 1, x, by_ + 6, z - 1, 'minecraft:ladder[facing=south]'); cv.box(x, by_ + 2, z - 2, x, by_ + 6, z - 2, 'minecraft:spruce_planks')
    cv.put(x - 1, by_ + 7, z + 1, 'minecraft:chest[facing=north,type=single,waterlogged=false]'); cv.chests.append((x - 1, by_ + 7, z + 1))
    for (a_, c_) in ((-3, -3), (3, 3)): cv.put(x + a_, by_ + 1, z + c_, 'minecraft:dark_oak_trapdoor[facing=north,half=bottom,open=true]')
# 投石機
tx_, tz_ = BX_, BZ_ + 1
cv.box(tx_ - 2, by_ + 1, tz_ - 1, tx_ + 2, by_ + 1, tz_ + 1, 'minecraft:dark_oak_planks')
cv.box(tx_ - 2, by_ + 2, tz_, tx_ - 2, by_ + 4, tz_, 'minecraft:dark_oak_log'); cv.box(tx_ + 2, by_ + 2, tz_, tx_ + 2, by_ + 4, tz_, 'minecraft:dark_oak_log')
for k in range(-4, 6): cv.put(tx_, by_ + 5 + (k // 3), tz_ + k, 'minecraft:stripped_dark_oak_log[axis=z]')
cv.put(tx_, by_ + 2, tz_ - 4, 'minecraft:cobblestone'); cv.put(tx_, by_ + 2, tz_ + 3, 'minecraft:chest[facing=south,type=single,waterlogged=false]'); cv.chests.append((tx_, by_ + 2, tz_ + 3))
for _ in range(10):
    a_, c_ = int(rng.integers(-20, 21)), int(rng.integers(-14, 15))
    x, z = BX_ + a_, BZ_ + c_
    if passable(cv.get(x, B.h(x, z) + 1, z)) and abs(c_ - 8) > 2 and abs(c_ + 8) > 2: cv.put(x, B.h(x, z) + 1, z, ['minecraft:skeleton_skull[rotation=3]', 'minecraft:iron_bars', 'minecraft:anvil[facing=north]', 'minecraft:cobweb'][int(rng.integers(0, 4))])
cv.claim(BX_ - 23, BZ_ - 17, BX_ + 23, BZ_ + 17, 'battlefield')

# 宿場（湖への道ぞい）：宿・厩舎・荷車
IX2, IZ2 = 42, 92
place(IX2, IZ2, '宿場')
B.house(IX2 - 8, IZ2 - 6, IX2 + 4, IZ2 + 4, door='n', floors=2, style='timber')
B.house(IX2 + 8, IZ2 - 4, IX2 + 16, IZ2 + 4, door='w', floors=1, style='farm')
for k in range(3):
    x = IX2 + 9 + k * 3; y_ = B.h(x, IZ2 + 7)
    if cv.free(x, IZ2 + 6, x + 1, IZ2 + 8): cv.put(x, y_ + 1, IZ2 + 7, 'minecraft:hay_block[axis=y]')
B.cart(IX2 - 4, IZ2 + 9, 'x'); B.lantern_post(IX2 - 10, IZ2 - 8); B.lantern_post(IX2 + 6, IZ2 + 8)
cv.claim(IX2 - 10, IZ2 - 8, IX2 + 18, IZ2 + 11, 'inn')

# ====================================================================== 自然物（木・岩・倒木・茂み・花）
def ok_ground(x, z, slope=1):
    if not cv.inb(x, z) or max(abs(x), abs(z)) > 186: return False
    if WATER[x + OFF, z + OFF] or (x, z) in road_cells: return False
    if not cv.free(x - 1, z - 1, x + 1, z + 1): return False
    h = B.h(x, z)
    return all(abs(B.h(x + a, z + c) - h) <= slope for a, c in ((1, 0), (-1, 0), (0, 1), (0, -1)))
# 古森（大きな木と暗い森）
for _ in range(900):
    a = rng.random() * math.tau; r = math.sqrt(rng.random()) * 62
    x, z = int(FOX + math.cos(a) * r), int(FOZ + math.sin(a) * r)
    if not ok_ground(x, z): continue
    k = rng.random()
    if k < 0.08 and cv.free(x - 4, z - 4, x + 5, z + 5): B.big_oak(x, z); cv.claim(x - 1, z - 1, x + 2, z + 2, 'tree')
    elif k < 0.45: B.tree(x, z, 'dark'); cv.claim(x - 1, z - 1, x + 2, z + 2, 'tree')
    elif k < 0.75: B.tree(x, z, 'oak'); cv.claim(x, z, x, z, 'tree')
    elif k < 0.85: B.fallen_log(x, z, int(rng.integers(4, 8)), 'x' if rng.random() < 0.5 else 'z', 'minecraft:dark_oak_log')
    else: B.bush(x, z, 'minecraft:azalea_leaves[persistent=true]')
# 雪山のトウヒ
for _ in range(500):
    x, z = int(rng.integers(60, 195)), int(rng.integers(-195, -40))
    if MTN[x + OFF, z + OFF] < 3 or not ok_ground(x, z, 2) or (x, z) in mine_cells: continue
    if B.h(x, z) > 26: continue
    if rng.random() < 0.6: B.tree(x, z, 'spruce'); cv.claim(x, z, x, z, 'tree')
# 草原の木立（散らばった林と1本の木）
for _ in range(3200):
    x, z = int(rng.integers(-190, 191)), int(rng.integers(-190, 191))
    if not ok_ground(x, z): continue
    if math.hypot(x, z) < 62: continue
    if MTN[x + OFF, z + OFF] > 3: continue
    if math.hypot(x - FOX, z - FOZ) < 64: continue
    if 'grass' not in cv.get(x, B.h(x, z), z): continue
    v = n4[x + OFF, z + OFF]
    k = rng.random()
    if v > 0.55 and k < 0.55: B.tree(x, z, 'birch' if rng.random() < 0.45 else 'oak'); cv.claim(x, z, x, z, 'tree')
    elif k < 0.07: B.tree(x, z, 'oak' if rng.random() < 0.7 else 'birch'); cv.claim(x, z, x, z, 'tree')
    elif k < 0.15: B.bush(x, z)
# 桜（湖の周り）
for _ in range(120):
    a = rng.random() * math.tau; r = LR * (1.15 + rng.random() * 0.4)
    x, z = int(LX + math.cos(a) * r), int(LZ + math.sin(a) * r)
    if ok_ground(x, z) and 'grass' in cv.get(x, B.h(x, z), z) and rng.random() < 0.5: B.tree(x, z, 'cherry'); cv.claim(x, z, x, z, 'tree')
# 岩・倒木・崩れた壁（遮蔽物：開けた所に多めに、射線を切る）
for _ in range(240):
    x, z = int(rng.integers(-185, 186)), int(rng.integers(-185, 186))
    if math.hypot(x, z) < 58 or not ok_ground(x, z, 2): continue
    k = rng.random()
    if k < 0.45: B.boulder(x, z, 1.5 + rng.random() * 2.2); cv.claim(x - 2, z - 2, x + 2, z + 2, 'rock')
    elif k < 0.65: B.fallen_log(x, z, int(rng.integers(4, 7)), 'x' if rng.random() < 0.5 else 'z'); cv.claim(x, z, x + 6, z + 6, 'log')
    elif k < 0.8 and cv.free(x - 1, z - 1, x + 8, z + 8): B.broken_wall(x, z, int(rng.integers(5, 9)), 'x' if rng.random() < 0.5 else 'z'); cv.claim(x, z, x + 8, z + 8, 'wall')
    else: B.bush(x, z)
# 草花
FLOW = ['minecraft:short_grass'] * 14 + ['minecraft:poppy', 'minecraft:dandelion', 'minecraft:cornflower', 'minecraft:oxeye_daisy', 'minecraft:azure_bluet', 'minecraft:allium']
for x in range(-188, 189):
    for z in range(-188, 189):
        h = B.h(x, z)
        if cv.get(x, h, z) != 'minecraft:grass_block' or cv.get(x, h + 1, z) != 'minecraft:air': continue
        if rng.random() < 0.10: cv.put(x, h + 1, z, FLOW[int(rng.integers(0, len(FLOW)))])
for x in range(FOX - 60, FOX + 61):
    for z in range(FOZ - 60, FOZ + 61):
        if not cv.inb(x, z): continue
        h = B.h(x, z)
        if cv.get(x, h + 1, z) == 'minecraft:air' and any(k in cv.get(x, h, z) for k in ('podzol', 'moss', 'grass')) and rng.random() < 0.06:
            cv.put(x, h + 1, z, ['minecraft:fern', 'minecraft:brown_mushroom', 'minecraft:red_mushroom', 'minecraft:moss_carpet'][int(rng.integers(0, 4))])
# 雪山の雪
for x in range(40, 201):
    for z in range(-200, -30):
        if not cv.inb(x, z): continue
        h = B.h(x, z)
        if h >= SNOWLINE - 4 and cv.get(x, h + 1, z) == 'minecraft:air' and not passable(cv.get(x, h, z)): cv.put(x, h + 1, z, 'minecraft:snow[layers=1]')

# ====================================================================== チェストを足す（足りない地域へ）
WANT_CHEST, WANT_RICH = 150, 14
def add_ground_chests(n, area_fn, tries=4000):
    added = 0; t = 0
    while added < n and t < tries:
        t += 1; x, z = area_fn()
        if not ok_ground(x, z) or math.hypot(x, z) < 50: continue
        h = B.h(x, z)
        if not passable(cv.get(x, h + 1, z)) or not passable(cv.get(x, h + 2, z)) or 'water' in cv.get(x, h + 1, z): continue
        if any(abs(x - c[0]) + abs(z - c[2]) < 18 for c in cv.chests + cv.riches): continue
        # 小さな遮蔽物を添える
        cv.chest(x, h + 1, z, ['north', 'south', 'east', 'west'][int(rng.integers(0, 4))])
        bx, bz = x + (1 if rng.random() < .5 else -1), z
        if passable(cv.get(bx, h + 1, bz)) and ok_ground(bx, bz): cv.put(bx, h + 1, bz, 'minecraft:barrel[facing=up]')
        cv.claim(x - 1, z - 1, x + 1, z + 1, 'chest'); added += 1
    return added
need = WANT_CHEST - len(cv.chests)
if need > 0: add_ground_chests(need, lambda: (int(rng.integers(-185, 186)), int(rng.integers(-185, 186))))

# ====================================================================== 鉱石（山肌・渓谷の壁・坑道の壁）
def add_ores(target):
    cand = []
    for x in range(-195, 196):
        for z in range(-195, 196):
            h = B.h(x, z)
            for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                u, v = x + dx, z + dz
                if not cv.inb(u, v): continue
                hn = B.h(u, v)
                # 隣の地面が自分より2以上低い＝自分の側面が露出（壁）
                if h - hn >= 2:
                    y = hn + 1
                    if cv.get(x, y, z) in ('minecraft:stone', 'minecraft:andesite', 'minecraft:deepslate', 'minecraft:tuff', 'minecraft:granite') and passable(cv.get(u, y, v)) and not WATER[u + OFF, v + OFF]:
                        cand.append((x, y, z))
    # 坑道の壁
    for (x, z) in mine_cells:
        for dx, dz in ((2, 0), (-2, 0), (0, 2), (0, -2)):
            if cv.get(x + dx, my + 2, z + dz) in ('minecraft:stone', 'minecraft:andesite', 'minecraft:snow_block', 'minecraft:dirt'): cand.append((x + dx, my + 2, z + dz))
    rng.shuffle(cand); placed = 0; used = []
    for (x, y, z) in cand:
        if placed >= target: break
        if any(abs(x - a) + abs(z - c) < 3 and abs(y - b) < 3 for a, b, c in used): continue
        if any(abs(x - c[0]) + abs(z - c[2]) <= 2 for c in cv.chests + cv.riches): continue
        deep = y <= -8
        k = (2 if rng.random() < 0.6 else 4) if deep else (1 if rng.random() < 0.6 else 3)
        cv.ore(x, y, z, k); used.append((x, y, z)); placed += 1
    return placed
print('ores', add_ores(190))

# ====================================================================== 開始地点（外周の環 r=115〜175、なるべく均等に）
SP = []
for k in range(48):
    base_a = k * math.tau / 48
    for t in range(200):
        a = base_a + (rng.random() - .5) * 0.1; r = 115 + rng.random() * 62
        x, z = int(round(math.cos(a) * r)), int(round(math.sin(a) * r))
        if not ok_ground(x, z) or max(abs(x), abs(z)) > 182: continue
        h = B.h(x, z)
        if not (passable(cv.get(x, h + 1, z)) and passable(cv.get(x, h + 2, z)) and passable(cv.get(x, h + 3, z))): continue
        if 'water' in cv.get(x, h + 1, z) or 'leaves' in cv.get(x, h, z) or CANYON_MASK[x + OFF, z + OFF] or h > 18: continue
        if any(math.hypot(x - a2, z - c2) < 14 for a2, _, c2 in SP): continue
        SP.append((x, h + 1, z)); break
    if len(SP) >= 40: break
cv.spawns = SP

B.connect()

# ====================================================================== 検証と修正
rep, bad_c, un_c, un_s = mk.validate(cv, 'br', start=(0, 30))
# 届かない・置けないチェストは近くの地面へ移す
moved = 0
for (x, y, z) in set(bad_c + un_c):
    lst = cv.riches if (x, y, z) in cv.riches else cv.chests
    lst.remove((x, y, z)); cv.put(x, y, z, 'minecraft:air')
    for d in range(1, 12):
        done = False
        for a in range(-d, d + 1):
            for c in (-d, d):
                for (u, v) in ((x + a, z + c), (x + c, z + a)):
                    if ok_ground(u, v):
                        h = B.h(u, v)
                        if passable(cv.get(u, h + 1, v)) and passable(cv.get(u, h + 2, v)) and 'water' not in cv.get(u, h + 1, v):
                            cv.put(u, h + 1, v, f'minecraft:chest[facing=north,type=single,waterlogged=false]'); lst.append((u, h + 1, v)); done = True; moved += 1; break
                if done: break
            if done: break
        if done: break
print('moved chests', moved)
rep, bad_c, un_c, un_s = mk.validate(cv, 'br', start=(0, 30))
assert rep['spawns'] >= 36, rep
assert rep['bad_spawns'] == 0, rep

# ====================================================================== 書き出し
mk.write_framework(ROOT)
OUT = f"{ROOT}/data/oa/function/map/internal/tiles"
for d in ('water', 'water_apply'):
    import shutil
    shutil.rmtree(f"{OUT}/{d}", ignore_errors=True)
lines = mk.write_tiles(ROOT, OUT, 'oa:map/internal/tiles', cv, head=HEAD)
MD = f"{ROOT}/data/oa/function/maps/br"; os.makedirs(MD, exist_ok=True)
mk.write_post(f"{MD}/post.mcfunction", 'oa:br', '地上', cv.spawns, PLACES, HEAD)
mk.write_supply_region(f"{MD}/supply_region.mcfunction", [p for p in PLACES if p[2] not in ('見張り台', '野営地', '物資置き場', '崩れた砦')] + [p for p in PLACES if p[2] in ('崩れた砦',)], HEAD)
np.savez_compressed(f"{ROOT}/source/map_br_target.npz", grid=cv.g, palette=np.array(cv.pal), y0=Y0)
json.dump({'size': [N, N], 'half': HALF, 'y_range': [Y0, TOP], 'seed': SEED, 'chests': cv.chests, 'rich': cv.riches, 'ores': cv.ores,
           'spawn_points': cv.spawns, 'places': PLACES, 'validation': rep}, open(f"{ROOT}/MAP_MANIFEST.json", 'w', encoding='utf-8'), ensure_ascii=False)
if PNG: mk.render(cv, PNG, 2)
print(json.dumps({'lines': lines, 'palette': len(cv.pal), 'chests': len(cv.chests), 'rich': len(cv.riches), 'ores': len(cv.ores), 'spawns': len(cv.spawns), 'places': len(PLACES)}, ensure_ascii=False))
