#!/usr/bin/env python3
"""OA Battle Royale 1.9.305: ネザー会場（oa:br_nether）を 400×400 で作り直す。
使い方: py -3 scripts/build_map_nether.py <repo root> [--png 真上.png] [--seed N]
（先に build_map_br.py を実行して区画の枠を作っておく）

世界観：地獄の文明の跡。中央の「業火の大要塞」を、溶岩に囲まれた黒曜の城・玄武岩の峡谷・真紅の森・歪んだ森・
巨人の化石（ソウルサンドの谷）・崩れた大橋・地獄の祭壇・廃れたピグリンの集落が囲む。外側は溶岩の海（岸は柵で囲む）。
- 溶岩は「溶岩の海」「城の堀」だけ。歩ける所との境には必ず柵か壁（理不尽な落下死を防ぐ）。
- 安置が縮んでも移動できないよう、溶岩の海より内側（半径およそ175）はすべて歩いてつながる（validate で検査）。
"""
import sys, os, math, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mapkit as mk
from mapkit import Canvas, HALF, N, OFF, passable
from buildkit import Builder, M

ROOT = sys.argv[1]
def arg(name, d=None): return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else d
SEED = int(arg('--seed', 20261206)); PNG = arg('--png')
HEAD = '# 生成: scripts/build_map_nether.py（直接編集しない）'
rng = np.random.default_rng(SEED)
Y0, TOP = -24, 40
cv = Canvas(Y0, TOP)
PLACES = []
def place(x, z, name): PLACES.append((x, z, name))

def smooth(scale, seed):
    r = np.random.default_rng(seed); k = N // scale + 3; a = r.random((k, k))
    xs = np.linspace(0, k - 3, N); i = xs.astype(int); f = xs - i; f = f * f * (3 - 2 * f)
    return (a[i][:, i] * (1 - f)[:, None] * (1 - f)[None, :] + a[i + 1][:, i] * f[:, None] * (1 - f)[None, :]
            + a[i][:, i + 1] * (1 - f)[:, None] * f[None, :] + a[i + 1][:, i + 1] * f[:, None] * f[None, :])
X, Z = np.meshgrid(np.arange(-OFF, OFF + 1), np.arange(-OFF, OFF + 1), indexing='ij')
n1 = smooth(60, SEED + 1) * 2 - 1; n2 = smooth(22, SEED + 2) * 2 - 1; n3 = smooth(12, SEED + 3)
# 歩ける陸地：角の丸い正方形（超楕円）半径 178 前後
SE = (np.abs(X) ** 4 + np.abs(Z) ** 4) ** 0.25
LANDR = 176 + 6 * n1
LAND = SE < LANDR
LAVA_Y = -3
Hf = 1.6 * n1 + 1.0 * n2
# 地域（角度で4つ＋中央）
ANG = np.degrees(np.arctan2(Z, X)) % 360
def blob(cx, cz, rad, amp, p=1.5):
    d = np.hypot(X - cx, Z - cz); return amp * np.clip(1 - d / rad, 0, 1) ** p
def flatten(cx, cz, rad, y, blend=12):
    global Hf
    d = np.hypot(X - cx, Z - cz); w = np.clip((d - rad) / blend, 0, 1); Hf = Hf * w + y * (1 - w)
# 玄武岩の峡谷（北東）は起伏が大きい
BAS = np.hypot(X - 125, Z + 118) < 62
Hf += np.where(BAS, 5 * n3 + 3 * n2, 0)
# ソウルサンドの谷（南）は低い
SOUL = np.hypot(X - 0, Z - 135) < 55
Hf -= blob(0, 135, 58, 5, 1.0)
# 外周の崖（陸の端は少し高く）
Hf += np.clip((SE - (LANDR - 14)), 0, None) * 0.35
flatten(0, 0, 50, 0, 14)
flatten(-120, -112, 40, 0, 10)
flatten(150, 12, 28, 1, 10)
flatten(0, -142, 22, 2, 10)
H = np.round(Hf).astype(int)
H = np.where(LAND, H, LAVA_Y - 4)
H = np.clip(H, Y0 + 3, TOP - 14)

# 地域の地表
CRIM = np.hypot(X + 130, Z - 112) < 66
WARP = np.hypot(X - 132, Z - 118) < 62
rn = rng.random((N, N))
P = cv.P
top = np.full((N, N), P('minecraft:netherrack'), np.uint16)
top = np.where(rn < 0.12, P('minecraft:blackstone'), top)
top = np.where(CRIM, np.where(rn < 0.85, P('minecraft:crimson_nylium'), P('minecraft:netherrack')), top)
top = np.where(WARP, np.where(rn < 0.85, P('minecraft:warped_nylium'), P('minecraft:netherrack')), top)
top = np.where(SOUL, np.where(rn < 0.8, P('minecraft:soul_soil'), np.where(rn < 0.9, P('minecraft:soul_sand'), P('minecraft:bone_block'))), top)
top = np.where(BAS, np.where(rn < 0.5, P('minecraft:basalt'), np.where(rn < 0.8, P('minecraft:blackstone'), P('minecraft:smooth_basalt'))), top)
sub = np.where(SOUL, P('minecraft:soul_soil'), np.where(BAS, P('minecraft:basalt'), P('minecraft:netherrack')))
for iy in range(cv.ny):
    y = iy + Y0
    col = np.where(y <= H - 3, P('minecraft:netherrack'), np.where(y <= H - 1, sub, np.where(y == H, top, 0))).astype(np.uint16)
    if y == Y0: col[:] = P('minecraft:bedrock')
    col = np.where(~LAND & (y > H) & (y <= LAVA_Y), P('minecraft:lava'), col)
    cv.g[:, :, iy] = col
B = Builder(cv, H, rng)
def h(x, z): return B.h(x, z)
GR = 'minecraft:netherrack'

# 溶岩の海の岸：柵（ネザーレンガの柵）と岸の縁石
shore = []
for x in range(-HALF, HALF + 1):
    for z in range(-HALF, HALF + 1):
        if not LAND[x + OFF, z + OFF]: continue
        if any(not LAND[min(N - 1, max(0, x + OFF + dx)), min(N - 1, max(0, z + OFF + dz))] for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1))):
            y = h(x, z); cv.put(x, y, z, 'minecraft:polished_blackstone'); cv.put(x, y + 1, z, 'minecraft:nether_brick_fence'); shore.append((x, z))
            cv.put(x, y + 2, z, 'minecraft:air')
# 外の溶岩の海の向こう：玄武岩の崖（会場の端）
E = np.maximum(np.abs(X), np.abs(Z))
for x in range(-HALF, HALF + 1):
    for z in range(-HALF, HALF + 1):
        if E[x + OFF, z + OFF] >= 194:
            hh = 6 + int(10 * n3[x + OFF, z + OFF]) + (E[x + OFF, z + OFF] - 194) * 2
            cv.box(x, LAVA_Y - 4, z, x, min(TOP - 2, LAVA_Y + hh), z, 'minecraft:basalt' if rn[x + OFF, z + OFF] < 0.6 else 'minecraft:blackstone')

# ====================================================================== 中央：業火の大要塞
place(0, 0, '業火の大要塞')
NB, RNB, CNB, CHB = 'minecraft:nether_bricks', 'minecraft:red_nether_bricks', 'minecraft:cracked_nether_bricks', 'minecraft:chiseled_nether_bricks'
PBB, PB, GB = 'minecraft:polished_blackstone_bricks', 'minecraft:polished_blackstone', 'minecraft:gilded_blackstone'
def nmat(x, y, z):
    v = (x * 7 + y * 3 + z * 5) % 9
    return CNB if v == 0 else RNB if v in (1, 2) else NB
G0 = 0
FW = 34
for x in range(-FW - 8, FW + 9):
    for z in range(-FW - 8, FW + 9):
        cv.box(x, G0 - 2, z, x, G0, z, PB if (x + z) % 2 else PBB); cv.box(x, G0 + 1, z, x, G0 + 30, z, 'minecraft:air'); H[x + OFF, z + OFF] = G0
# 堀（溶岩、深さ2、内側と外側に柵）と4つの橋
for x in range(-FW - 6, FW + 7):
    for z in range(-FW - 6, FW + 7):
        e = max(abs(x), abs(z))
        if FW + 2 <= e <= FW + 4 and min(abs(x), abs(z)) > 3:
            cv.box(x, G0 - 2, z, x, G0, z, 'minecraft:lava'); cv.put(x, G0 - 3, z, PB)
        if e in (FW + 1, FW + 5) and min(abs(x), abs(z)) > 3: cv.put(x, G0 + 1, z, 'minecraft:nether_brick_fence')
# 外壁（高さ8、上に通路、胸壁）
for x in range(-FW, FW + 1):
    for z in range(-FW, FW + 1):
        e = max(abs(x), abs(z))
        if e < FW - 2: continue
        for y in range(G0 + 1, G0 + 8): cv.put(x, y, z, nmat(x, y, z))
        cv.put(x, G0 + 8, z, NB if e != FW - 1 else 'minecraft:nether_brick_slab[type=bottom]')
        cv.put(x, G0 + 8, z, NB)
        if e == FW and (x + z) % 2 == 0: cv.put(x, G0 + 9, z, 'minecraft:nether_brick_fence')
# 門（4方向、幅5）
for (dx, dz) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
    for k in range(0, 3):
        for s_ in range(-2, 3):
            px, pz = (dx * (FW - k), s_) if dx else (s_, dz * (FW - k))
            cv.box(px, G0 + 1, pz, px, G0 + 5, pz, 'minecraft:air')
    for s_ in (-3, 3):
        px, pz = (dx * FW, s_) if dx else (s_, dz * FW)
        cv.box(px, G0 + 1, pz, px, G0 + 11, pz, CHB)
        cv.put(px, G0 + 12, pz, 'minecraft:soul_lantern[hanging=false]')
# 城壁の上へ（内側の階段4つ）
for (sx_, sz_, ddx, ddz) in ((-20, -FW + 3, 1, 0), (20, FW - 3, -1, 0), (-FW + 3, 20, 0, -1), (FW - 3, -20, 0, 1)):
    for i in range(7):
        x, z = sx_ + ddx * i, sz_ + ddz * i
        for w_ in (0, 1):
            ox, oz = (0, w_ * (1 if sz_ < 0 else -1)) if ddz == 0 else (w_ * (1 if sx_ < 0 else -1), 0)
            cv.box(x + ox, G0 + 1, z + oz, x + ox, G0 + 1 + i, z + oz, NB)
# 角の塔（四角、3階、はしご）
for (sx_, sz_) in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
    cx, cz = sx_ * FW, sz_ * FW
    for a in range(-4, 5):
        for c in range(-4, 5):
            e = max(abs(a), abs(c))
            if e == 4:
                for y in range(G0 + 1, G0 + 17): cv.put(cx + a, y, cz + c, nmat(cx + a, y, cz + c))
                if (a + c) % 2 == 0: cv.put(cx + a, G0 + 17, cz + c, 'minecraft:nether_brick_fence')
            else:
                cv.box(cx + a, G0 + 1, cz + c, cx + a, G0 + 16, cz + c, 'minecraft:air')
                for fy in (G0 + 8, G0 + 16): cv.put(cx + a, fy, cz + c, 'minecraft:crimson_planks')
    lx, lz = cx + sx_ * 3, cz
    cv.box(lx, G0 + 1, lz, lx, G0 + 16, lz, f"minecraft:ladder[facing={'west' if sx_ > 0 else 'east'}]")
    # 中庭からの入口・城壁の通路からの入口
    for k in range(1, 4):
        cv.box(cx - sx_ * 4, G0 + 1, cz - sz_ * k, cx - sx_ * 4, G0 + 3, cz - sz_ * k, 'minecraft:air') if False else None
    cv.box(cx - sx_ * 4, G0 + 1, cz - sz_ * 3, cx - sx_ * 4, G0 + 3, cz - sz_ * 3, 'minecraft:air')
    cv.box(cx - sx_ * 3, G0 + 1, cz - sz_ * 4, cx - sx_ * 3, G0 + 3, cz - sz_ * 4, 'minecraft:air')
    cv.box(cx - sx_ * 4, G0 + 9, cz - sz_ * 1, cx - sx_ * 4, G0 + 10, cz - sz_ * 1, 'minecraft:air')
    cv.box(cx - sx_ * 1, G0 + 9, cz - sz_ * 4, cx - sx_ * 1, G0 + 10, cz - sz_ * 4, 'minecraft:air')
    cv.chest(cx - sx_ * 2, G0 + 17, cz - sz_ * 2, 'north')
    cv.chest(cx + sx_ * 2, G0 + 9, cz + sz_ * 2, 'north')
# 天守（20×20、2階、上位チェスト）
K = 10
for x in range(-K, K + 1):
    for z in range(-K, K + 1):
        e = max(abs(x), abs(z))
        cv.put(x, G0, z, GB if (abs(x) + abs(z)) % 6 == 0 else ('minecraft:crimson_planks' if e < K else PB))
        if e == K:
            for y in range(G0 + 1, G0 + 13): cv.put(x, y, z, PBB if y % 6 else CHB)
for x in range(-K + 1, K):
    for z in range(-K + 1, K):
        cv.put(x, G0 + 6, z, 'minecraft:crimson_planks'); cv.put(x, G0 + 12, z, 'minecraft:polished_blackstone_bricks')
cv.box(-2, G0 + 6, -2, 2, G0 + 6, 2, 'minecraft:air')
for a in range(-3, 4):
    for c in range(-3, 4):
        if max(abs(a), abs(c)) == 3 and not (a == 3 and abs(c) <= 1): cv.put(a, G0 + 7, c, 'minecraft:crimson_fence')
for k in range(6):
    for w_ in (0, 1): cv.box(-K + 1 + w_, G0 + 1, 2 + k, -K + 1 + w_, G0 + 1 + k, 2 + k, PB); cv.box(-K + 1 + w_, G0 + 2 + k, 2 + k, -K + 1 + w_, G0 + 4 + k, 2 + k, 'minecraft:air')
for (dx, dz) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
    for s_ in (-1, 0, 1):
        px, pz = (dx * K, s_) if dx else (s_, dz * K)
        cv.box(px, G0 + 1, pz, px, G0 + 3, pz, 'minecraft:air')
for f in range(2):
    for s_ in range(-K + 3, K - 2, 4):
        if abs(s_) <= 1: continue
        for (px, pz) in ((s_, -K), (s_, K), (-K, s_), (K, s_)): cv.box(px, G0 + 2 + 6 * f, pz, px, G0 + 3 + 6 * f, pz, 'minecraft:iron_bars')
# 屋根：とがった黒石の尖塔（2段ずつ）
for k in range(0, 6):
    r_ = K - 1 - k * 2
    if r_ < 0: break
    for a in range(-r_, r_ + 1):
        for c in range(-r_, r_ + 1):
            if max(abs(a), abs(c)) == r_: cv.box(a, G0 + 13 + 2 * k, c, a, G0 + 14 + 2 * k, c, PBB if k % 2 else 'minecraft:blackstone')
cv.box(0, G0 + 23, 0, 0, G0 + 26, 0, 'minecraft:crying_obsidian')
cv.chest(-7, G0 + 1, -7, 'south', rich=True); cv.chest(7, G0 + 1, 7, 'north', rich=True); cv.chest(7, G0 + 7, -7, 'south', rich=True); cv.chest(-7, G0 + 7, 7, 'north')
for (a, c) in ((-7, 0), (7, 0), (0, -7), (0, 7)): cv.box(a, G0 + 1, c, a, G0 + 5, c, 'minecraft:crimson_hyphae') if (a, c) != (-7, 0) else None
# 中庭：溶岩だまりではなく火鉢（ソウルランタン）と遮蔽物の低い壁
for (a, c) in ((-18, -8), (18, 8), (-8, 18), (8, -18), (-22, 22), (22, -22)):
    cv.box(a - 1, G0 + 1, c, a + 1, G0 + 2, c, NB); cv.put(a, G0 + 3, c, 'minecraft:soul_lantern[hanging=false]')
for (a, c) in ((-22, -12), (22, 12), (12, -22), (-12, 22)):
    B.house(a - 4, c - 3, a + 4, c + 3, door='s' if c < 0 else 'n', floors=1, style='nether', y=G0, ground=PB, fillb=GR)
for (a, c, f) in ((-26, 0, 'east'), (26, 0, 'west'), (0, 26, 'north'), (0, -26, 'south')): cv.chest(a, G0 + 1, c + (2 if a else 0), f)
cv.claim(-FW - 8, -FW - 8, FW + 8, FW + 8, 'fortress')
# 要塞から外への道（黒石の舗装）
for (dx, dz) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
    for k in range(FW + 9, FW + 30):
        for s_ in range(-2, 3):
            px, pz = (dx * k, s_) if dx else (s_, dz * k)
            hh = h(px, pz)
            if LAND[px + OFF, pz + OFF]: cv.put(px, hh, pz, 'minecraft:polished_blackstone_bricks' if rng.random() < 0.7 else 'minecraft:blackstone')

# ====================================================================== 北西：溶岩に囲まれた黒曜の城
place(-120, -112, '黒曜の城')
CX, CZ = -120, -112
for a in range(-34, 35):
    for c in range(-34, 35):
        x, z = CX + a, CZ + c; d = math.hypot(a, c)
        if d <= 16: cv.box(x, -2, z, x, 0, z, 'minecraft:blackstone'); cv.box(x, 1, z, x, 24, z, 'minecraft:air'); H[x + OFF, z + OFF] = 0
        elif d <= 26 + 2 * n1[x + OFF, z + OFF]:
            cv.box(x, -4, z, x, -3, z, 'minecraft:blackstone'); cv.box(x, -2, z, x, -1, z, 'minecraft:lava'); cv.box(x, 0, z, x, 12, z, 'minecraft:air'); H[x + OFF, z + OFF] = -3
        elif d <= 28 + 2 * n1[x + OFF, z + OFF]:
            hh = h(x, z); cv.box(x, -4, z, x, max(hh, 0), z, 'minecraft:blackstone'); cv.put(x, max(hh, 0) + 1, z, 'minecraft:nether_brick_fence'); H[x + OFF, z + OFF] = max(hh, 0)
for a in range(-16, 17):
    for c in range(-16, 17):
        if 15.3 < math.hypot(a, c) <= 16.5: cv.put(CX + a, 1, CZ + c, 'minecraft:nether_brick_fence')
# 橋2本（東・南）
for (dx, dz) in ((1, 0), (0, 1), (-1, 0)):
    for k in range(14, 31):
        for s_ in (-1, 0, 1):
            px, pz = (CX + dx * k, CZ + s_) if dx else (CX + s_, CZ + dz * k)
            cv.put(px, 0, pz, PBB); cv.box(px, 1, pz, px, 3, pz, 'minecraft:air'); cv.box(px, -2, pz, px, -1, pz, PB); H[px + OFF, pz + OFF] = 0
        for s_ in (-2, 2):
            px, pz = (CX + dx * k, CZ + s_) if dx else (CX + s_, CZ + dz * k)
            cv.put(px, 0, pz, PBB); cv.put(px, 1, pz, 'minecraft:nether_brick_fence'); H[px + OFF, pz + OFF] = 0
    for s_ in range(-3, 4):
        px, pz = (CX + dx * 15, CZ + s_) if dx else (CX + s_, CZ + dz * 15)
        cv.box(px, 1, pz, px, 2, pz, 'minecraft:air')
# 城：黒曜石と泣く黒曜石の円塔
B.round_tower(CX, CZ, 7, 18, y=0, wall='obsidian', wall2='crying_obsidian', top='crenel', door='e', chest_top=True, rich=True, floors_every=6, ground=PB, fillb='minecraft:blackstone', floor='minecraft:crimson_planks')
for (a, c) in ((-11, -6), (6, 11), (-6, 11)):
    B.round_tower(CX + a, CZ + c, 2, 9, y=0, wall='polished_blackstone_bricks', wall2='cracked_polished_blackstone_bricks', top='crenel', door='e' if a < 0 else 'n', chest_top=True, ground=PB, fillb='minecraft:blackstone', floor='minecraft:crimson_planks')
cv.chest(CX + 3, 1, CZ - 4, 'west', rich=False); cv.chest(CX - 4, 7, CZ + 3, 'east')
cv.claim(CX - 30, CZ - 30, CX + 30, CZ + 30, 'castle')

# ====================================================================== 北東：玄武岩の峡谷
place(125, -118, '玄武岩の峡谷')
for _ in range(220):
    a = rng.random() * math.tau; r = math.sqrt(rng.random()) * 58
    x, z = int(125 + math.cos(a) * r), int(-118 + math.sin(a) * r)
    if not LAND[x + OFF, z + OFF] or not cv.free(x - 1, z - 1, x + 1, z + 1): continue
    hh = int(rng.integers(3, 12)) if rng.random() < 0.7 else int(rng.integers(12, 18))
    y = h(x, z); w_ = 1 if rng.random() < 0.7 else 2
    for a2 in range(w_):
        for c2 in range(w_): cv.box(x + a2, y + 1, z + c2, x + a2, y + hh, z + c2, 'minecraft:basalt[axis=y]' if rng.random() < 0.7 else 'minecraft:polished_basalt[axis=y]')
    cv.claim(x - 1, z - 1, x + w_, z + w_, 'pillar')
# 峡谷の中の見張り小屋
B.house(118, -126, 126, -118, door='s', floors=2, style='blackstone', ground='minecraft:blackstone', fillb='minecraft:basalt')
B.house(140, -100, 147, -93, door='w', floors=1, style='blackstone', ground='minecraft:blackstone', fillb='minecraft:basalt')
cv.chest(110, h(110, -140) + 1, -140, 'south')

# ====================================================================== 南西：真紅の森（巨大なキノコの木と狩りの小屋）
place(-130, 112, '真紅の森')
def fungus(x, z, kind='crimson', big=False):
    y = h(x, z)
    if not LAND[x + OFF, z + OFF] or not passable(cv.get(x, y + 1, z)): return False
    stem = f'minecraft:{kind}_stem'; wart = 'minecraft:nether_wart_block' if kind == 'crimson' else 'minecraft:warped_wart_block'
    hh = int(rng.integers(11, 17)) if big else int(rng.integers(5, 9)); sz = 2 if big else 1
    for a in range(sz):
        for c in range(sz): cv.box(x + a, y + 1, z + c, x + a, y + hh, z + c, stem)
    R_ = 4 if big else 2
    for k in range(0, 3 if big else 2):
        rr = R_ - k
        for a in range(-rr - (1 if big else 0), rr + sz):
            for c in range(-rr - (1 if big else 0), rr + sz):
                if passable(cv.get(x + a, y + hh + k, z + c)) and (a - (sz - 1) / 2) ** 2 + (c - (sz - 1) / 2) ** 2 <= (rr + 0.6) ** 2: cv.put(x + a, y + hh + k, z + c, wart)
    for a in range(-R_, R_ + sz):
        for c in range(-R_, R_ + sz):
            if rng.random() < 0.3 and max(abs(a - (sz - 1) / 2), abs(c - (sz - 1) / 2)) >= R_ - 0.5: cv.box(x + a, y + hh - int(rng.integers(1, 4)), z + c, x + a, y + hh - 1, z + c, wart)
    cv.put(x + (1 if rng.random() < .5 else -1), y + hh - 1, z, 'minecraft:shroomlight')
    if kind == 'crimson' and rng.random() < 0.4:
        for k in range(1, int(rng.integers(2, 5))): cv.put(x - 1, y + hh - k, z + 1, 'minecraft:weeping_vines') if passable(cv.get(x - 1, y + hh - k, z + 1)) else None
    return True
for _ in range(420):
    a = rng.random() * math.tau; r = math.sqrt(rng.random()) * 64
    x, z = int(-130 + math.cos(a) * r), int(112 + math.sin(a) * r)
    if not cv.free(x - 3, z - 3, x + 3, z + 3): continue
    big = rng.random() < 0.12
    if fungus(x, z, 'crimson', big): cv.claim(x - (1 if big else 0), z - (1 if big else 0), x + (2 if big else 1), z + (2 if big else 1), 'fungus')
B.house(-140, 100, -130, 108, door='e', floors=2, style='crimson', ground='minecraft:crimson_nylium', fillb=GR)
B.house(-112, 130, -104, 138, door='n', floors=1, style='crimson', ground='minecraft:crimson_nylium', fillb=GR)

# ====================================================================== 南東：歪んだ森（崩れたポータル）
place(132, 118, '歪んだ森')
for _ in range(400):
    a = rng.random() * math.tau; r = math.sqrt(rng.random()) * 60
    x, z = int(132 + math.cos(a) * r), int(118 + math.sin(a) * r)
    if not cv.free(x - 3, z - 3, x + 3, z + 3): continue
    big = rng.random() < 0.12
    if fungus(x, z, 'warped', big): cv.claim(x - (1 if big else 0), z - (1 if big else 0), x + (2 if big else 1), z + (2 if big else 1), 'fungus')
PX_, PZ_ = 138, 108
py_ = h(PX_, PZ_)
B.level(PX_ - 6, PZ_ - 4, PX_ + 6, PZ_ + 4, py_, top='minecraft:warped_nylium', fill=GR)
for a in range(-2, 3):
    for k in range(0, 7):
        if a in (-2, 2) or k in (0, 6):
            if rng.random() < 0.8: cv.put(PX_ + a, py_ + 1 + k, PZ_, 'minecraft:obsidian' if rng.random() < 0.7 else 'minecraft:crying_obsidian')
cv.chest(PX_, py_ + 1, PZ_ + 2, 'north', rich=True)
cv.claim(PX_ - 6, PZ_ - 4, PX_ + 6, PZ_ + 4, 'portal')
place(PX_, PZ_, '崩れたポータル')
B.house(118, 136, 126, 144, door='n', floors=1, style='warped', ground='minecraft:warped_nylium', fillb=GR)

# ====================================================================== 南：ソウルサンドの谷と巨人の化石
place(0, 138, '巨人の化石')
FX_, FZ_ = 0, 138
fy_ = h(FX_, FZ_)
# 背骨（東西）と肋骨のアーチ
for k in range(-24, 25):
    x = FX_ + k; y = h(x, FZ_) + 5 + int(2 * math.cos(k / 8))
    cv.box(x, y, FZ_, x, y + 1, FZ_, 'minecraft:bone_block[axis=x]')
    if k % 5 == 0 and abs(k) < 20:
        for s_ in (-1, 1):
            for t in range(0, 9):
                zz = FZ_ + s_ * (2 + t); yy = y - int(t * t / 10)
                if yy > h(x, zz): cv.put(x, yy, zz, 'minecraft:bone_block[axis=z]')
# 頭骨（西の端、中に入れる）
SKX = FX_ - 30
sy = h(SKX, FZ_)
for a in range(-6, 7):
    for b in range(0, 9):
        for c in range(-5, 6):
            d = (a / 6) ** 2 + ((b - 4) / 4.5) ** 2 + (c / 5) ** 2
            if 0.72 < d <= 1: cv.put(SKX + a, sy + b, FZ_ + c, 'minecraft:bone_block')
            elif d <= 0.72 and b >= 1: cv.put(SKX + a, sy + b, FZ_ + c, 'minecraft:air')
for c in (-2, 2): cv.box(SKX - 6, sy + 5, FZ_ + c - 1, SKX - 5, sy + 6, FZ_ + c, 'minecraft:air')   # 目
cv.box(SKX + 5, sy + 1, FZ_ - 1, SKX + 6, sy + 3, FZ_ + 1, 'minecraft:air')                       # 首の入口
cv.box(SKX - 3, sy + 1, FZ_ - 3, SKX - 6, sy + 2, FZ_ + 3, 'minecraft:air')
cv.box(SKX - 7, sy + 1, FZ_ - 2, SKX - 5, sy + 2, FZ_ + 2, 'minecraft:air')                       # 口の入口
cv.box(SKX - 4, sy, FZ_ - 4, SKX + 4, sy, FZ_ + 4, 'minecraft:soul_soil')
cv.chest(SKX, sy + 1, FZ_, 'east', rich=True)
cv.claim(SKX - 7, FZ_ - 6, FX_ + 25, FZ_ + 10, 'fossil')
for _ in range(40):
    x, z = int(rng.integers(-50, 51)), int(rng.integers(90, 180))
    if SOUL[x + OFF, z + OFF] and cv.free(x - 1, z - 1, x + 1, z + 1):
        y = h(x, z)
        if rng.random() < 0.5: cv.box(x, y + 1, z, x, y + int(rng.integers(2, 5)), z, 'minecraft:bone_block[axis=y]')
        else: cv.box(x, y + 1, z, x, y + 2, z, 'minecraft:nether_brick_fence'); cv.put(x, y + 3, z, 'minecraft:soul_lantern[hanging=false]')
        cv.claim(x, z, x, z, 'bone')

# ====================================================================== 西：崩れた大橋（乾いた谷にかかる）
place(-150, 4, '崩れた大橋')
for x in range(-178, -122):
    for z in range(-12, 21):
        if not LAND[x + OFF, z + OFF]: continue
        d = abs(z - 4 - 3 * math.sin(x / 9))
        if d < 10:
            depth = int(round(7 * (1 - d / 10)))
            if depth <= 0: continue
            y = h(x, z) - depth
            cv.box(x, y + 1, z, x, h(x, z) + 4, z, 'minecraft:air'); cv.put(x, y, z, 'minecraft:blackstone' if rng.random() < 0.5 else 'minecraft:basalt'); H[x + OFF, z + OFF] = y
# 谷の両側から降りる坂
for (x, s_) in ((-170, 1), (-130, -1)):
    for k in range(0, 9):
        zz = 4 - 9 + k
        pass
# 橋（北→南）、真ん中が崩れている
for x in range(-160, -139):
    for z in range(-10, 19):
        if abs(x + 150) <= 2:
            gap = abs(z - 4) <= 2
            if not gap:
                cv.put(x, 1, z, NB)
                if abs(x + 150) == 2: cv.put(x, 2, z, 'minecraft:nether_brick_fence')
        if abs(x + 150) <= 2 and z in (-6, 0, 8, 14):
            cv.box(x, h(x, z), z, x, 0, z, NB)
for z in range(-3, 12): pass
# 落ちた橋の破片
for (x, z) in ((-150, 4), (-152, 6), (-148, 2)): cv.box(x, h(x, z) + 1, z, x + 1, h(x, z) + 1, z + 1, CNB)
# 谷の両岸をつなぐ坂（東西の端）
for (x0, dirx) in ((-176, 1), (-124, -1)):
    for k in range(10):
        for z in range(-2, 11):
            x = x0 + dirx * k
            if LAND[x + OFF, z + OFF]:
                t = max(h(x, z), 0 - k)
cv.chest(-150, h(-150, 4) + 1, 6, 'north', rich=True); cv.chest(-163, h(-163, 6) + 1, 6, 'east')
cv.claim(-178, -12, -122, 21, 'gorge')

# ====================================================================== 北：地獄の祭壇
place(0, -142, '地獄の祭壇')
AX, AZ = 0, -142
ay = h(AX, AZ)
for a in range(-14, 15):
    for c in range(-14, 15):
        d = math.hypot(a, c)
        if d <= 14: cv.put(AX + a, ay, AZ + c, PBB if int(d) % 3 else GB); cv.box(AX + a, ay + 1, AZ + c, AX + a, ay + 20, AZ + c, 'minecraft:air'); H[AX + a + OFF, AZ + c + OFF] = ay
for k in range(8):
    a = k * math.tau / 8; x, z = AX + round(math.cos(a) * 11), AZ + round(math.sin(a) * 11)
    hh = 6 + (k % 3) * 2
    cv.box(x, ay + 1, z, x, ay + hh, z, 'minecraft:obsidian'); cv.put(x, ay + hh + 1, z, 'minecraft:crying_obsidian')
for a in range(-3, 4):
    for c in range(-3, 4):
        if max(abs(a), abs(c)) <= 3: cv.put(AX + a, ay + 1, AZ + c, 'minecraft:polished_blackstone_slab[type=bottom]')
cv.box(AX - 1, ay + 1, AZ - 1, AX + 1, ay + 1, AZ + 1, PBB)
cv.chest(AX, ay + 2, AZ, 'south', rich=True)
cv.put(AX - 2, ay + 2, AZ - 2, 'minecraft:soul_lantern[hanging=false]'); cv.put(AX + 2, ay + 2, AZ + 2, 'minecraft:soul_lantern[hanging=false]')
cv.claim(AX - 14, AZ - 14, AX + 14, AZ + 14, 'altar')

# ====================================================================== 東：廃れたピグリンの集落
place(150, 12, 'ピグリンの集落')
for (a, c, w_, d_, dr) in ((-14, -14, 7, 6, 's'), (4, -16, 8, 7, 's'), (14, -2, 6, 8, 'w'), (-16, 2, 7, 7, 'e'), (2, 10, 8, 6, 'n'), (-8, 14, 6, 6, 'n')):
    x1, z1 = 150 + a, 12 + c
    if cv.free(x1, z1, x1 + w_, z1 + d_, 1): B.house(x1, z1, x1 + w_, z1 + d_, door=dr, floors=1, style='blackstone', ruined=0.3, ground='minecraft:blackstone', fillb=GR)
for (a, c) in ((0, 0), (-4, 6), (6, -6)):
    x, z = 150 + a, 12 + c; y = h(x, z)
    cv.put(x, y + 1, z, 'minecraft:gold_block' if rng.random() < 0.3 else 'minecraft:barrel[facing=up]')
cv.claim(126, -12, 174, 36, 'piglin')

# ====================================================================== 小さな地点（砦の廃墟・見張り台・物資）
def bastion(x, z):
    y = h(x, z); B.level(x - 6, z - 6, x + 6, z + 6, y, top=PB, fill=GR, margin=2)
    doors = set(int(v) for v in rng.permutation(4)[:2])
    for a in range(-6, 7):
        for c in range(-6, 7):
            if max(abs(a), abs(c)) != 6: continue
            door = (0 in doors and a == 6 and abs(c) <= 1) or (1 in doors and a == -6 and abs(c) <= 1) or (2 in doors and c == 6 and abs(a) <= 1) or (3 in doors and c == -6 and abs(a) <= 1)
            corner = abs(a) == 6 and abs(c) == 6
            for yy in range(y + 1, y + (6 if corner else 5)):
                if door and yy <= y + 3: continue
                if not corner and yy >= y + 3 and rng.random() < 0.25: continue
                cv.put(x + a, yy, z + c, PBB if rng.random() < 0.6 else 'minecraft:blackstone')
    for (a, c) in ((-3, -3), (3, 3)): cv.box(x + a, y + 1, z + c, x + a, y + 3, z + c, PBB)
    cv.put(x, y + 1, z, GB); cv.chest(x, y + 1, z + 2, 'north'); cv.chest(x + 2, y + 1, z, 'west')
    cv.claim(x - 7, z - 7, x + 7, z + 7, 'bastion')
def ntower(x, z):
    y = h(x, z); B.level(x - 3, z - 3, x + 3, z + 3, y, top=PB, fill=GR, margin=2)
    for a in range(-2, 3):
        for c in range(-2, 3):
            if max(abs(a), abs(c)) == 2:
                for yy in range(y + 1, y + 9): cv.put(x + a, yy, z + c, nmat(x + a, yy, z + c))
            else: cv.box(x + a, y + 1, z + c, x + a, y + 8, z + c, 'minecraft:air')
    cv.box(x - 1, y + 8, z - 1, x + 1, y + 8, z + 1, 'minecraft:crimson_planks')
    cv.box(x, y + 1, z + 1, x, y + 8, z + 1, 'minecraft:ladder[facing=north]')
    cv.box(x, y + 1, z - 2, x, y + 2, z - 2, 'minecraft:air')
    for a in range(-2, 3):
        for c in range(-2, 3):
            if max(abs(a), abs(c)) == 2 and (a + c) % 2 == 0: cv.put(x + a, y + 9, z + c, 'minecraft:nether_brick_fence')
    cv.chest(x - 1, y + 9, z - 1, 'south'); cv.claim(x - 3, z - 3, x + 3, z + 3, 'ntower')
small = [(-60, -60, 'b'), (60, 60, 'b'), (-70, 50, 'b'), (70, -55, 'b'), (-100, -10, 'b'), (95, 40, 'b'), (-40, 100, 'b'), (40, -100, 'b'),
         (-150, -60, 't'), (150, -50, 't'), (-60, 160, 't'), (60, 165, 't'), (-90, -160, 't'), (80, -160, 't'), (165, 75, 't'), (-170, 60, 't')]
for (x, z, k) in small:
    if not LAND[x + OFF, z + OFF] or not cv.free(x - 8, z - 8, x + 8, z + 8): continue
    (bastion if k == 'b' else ntower)(x, z)
    place(x, z, '砦の廃墟' if k == 'b' else '見張りの塔')
# 遮蔽物：岩・低い壁
def ok_ground(x, z, slope=1):
    if not cv.inb(x, z) or not LAND[x + OFF, z + OFF]: return False
    if not cv.free(x - 1, z - 1, x + 1, z + 1): return False
    y = h(x, z)
    if not passable(cv.get(x, y + 1, z)) or SE[x + OFF, z + OFF] > LANDR[x + OFF, z + OFF] - 4: return False
    return all(abs(h(x + a, z + c) - y) <= slope for a, c in ((1, 0), (-1, 0), (0, 1), (0, -1)))
for _ in range(260):
    x, z = int(rng.integers(-175, 176)), int(rng.integers(-175, 176))
    if math.hypot(x, z) < 50 or not ok_ground(x, z, 2): continue
    k = rng.random()
    if k < 0.5: B.boulder(x, z, 1.5 + rng.random() * 2, mats=('blackstone', 'basalt', 'netherrack', 'magma_block' if rng.random() < 0.05 else 'blackstone')); cv.claim(x - 2, z - 2, x + 2, z + 2, 'rock')
    elif k < 0.75: B.broken_wall(x, z, int(rng.integers(5, 9)), 'x' if rng.random() < .5 else 'z', mats=('nether_bricks', 'red_nether_bricks', 'cracked_nether_bricks', 'polished_blackstone_bricks')); cv.claim(x, z, x + 8, z + 8, 'wall')
    else:
        y = h(x, z); hh = int(rng.integers(3, 8))
        cv.box(x, y + 1, z, x, y + hh, z, 'minecraft:basalt[axis=y]'); cv.claim(x, z, x, z, 'spire')
# 根と芽
for x in range(-176, 177):
    for z in range(-176, 177):
        if not LAND[x + OFF, z + OFF]: continue
        y = h(x, z); t = cv.get(x, y, z)
        if cv.get(x, y + 1, z) != 'minecraft:air' or rng.random() > 0.07: continue
        if 'crimson_nylium' in t: cv.put(x, y + 1, z, 'minecraft:crimson_roots' if rng.random() < 0.7 else 'minecraft:crimson_fungus')
        elif 'warped_nylium' in t: cv.put(x, y + 1, z, 'minecraft:warped_roots' if rng.random() < 0.6 else 'minecraft:nether_sprouts')

# ====================================================================== チェストを足す
WANT = 150
def add_ground_chests(n):
    added = 0; t = 0
    while added < n and t < 6000:
        t += 1; x, z = int(rng.integers(-172, 173)), int(rng.integers(-172, 173))
        if not ok_ground(x, z) or math.hypot(x, z) < 46: continue
        y = h(x, z)
        if any(abs(x - c[0]) + abs(z - c[2]) < 20 for c in cv.chests + cv.riches): continue
        cv.chest(x, y + 1, z, ['north', 'south', 'east', 'west'][int(rng.integers(0, 4))])
        if rng.random() < 0.6: cv.put(x + 1, y + 1, z, 'minecraft:nether_brick_fence' if rng.random() < .5 else 'minecraft:polished_blackstone_bricks')
        cv.claim(x - 1, z - 1, x + 1, z + 1, 'chest'); added += 1
    return added
need = WANT - len(cv.chests)
if need > 0: print('ground chests', add_ground_chests(need))

# ====================================================================== 鉱石（石炭とレッドストーンの見た目。地上と同じ報酬：1.9.114 から）
def add_ores(target):
    placed = 0; t = 0; used = []
    while placed < target and t < 20000:
        t += 1; x, z = int(rng.integers(-174, 175)), int(rng.integers(-174, 175))
        if not ok_ground(x, z) or math.hypot(x, z) < 40: continue
        if any(abs(x - a) + abs(z - c) < 6 for a, c in used): continue
        y = h(x, z) + 1
        kind = 1 if placed % 2 == 0 else 3
        cv.ore(x, y, z, kind); used.append((x, z)); placed += 1
    return placed
print('ores', add_ores(180))

# ====================================================================== 開始地点
SP = []
for k in range(48):
    base_a = k * math.tau / 48
    for t in range(300):
        a = base_a + (rng.random() - .5) * 0.12; r = 105 + rng.random() * 60
        x, z = int(round(math.cos(a) * r)), int(round(math.sin(a) * r))
        if not ok_ground(x, z): continue
        y = h(x, z)
        if not all(passable(cv.get(x, y + k_, z)) for k_ in (1, 2, 3)) or 'lava' in cv.get(x, y, z): continue
        if any(math.hypot(x - a2, z - c2) < 14 for a2, _, c2 in SP): continue
        SP.append((x, y + 1, z)); break
    if len(SP) >= 40: break
cv.spawns = SP
B.connect()

# ====================================================================== 検証
rep, bad_c, un_c, un_s = mk.validate(cv, 'nether', start=(0, 20))
for (x, y, z) in set(bad_c + un_c):
    lst = cv.riches if (x, y, z) in cv.riches else cv.chests
    lst.remove((x, y, z)); cv.put(x, y, z, 'minecraft:air')
rep, bad_c, un_c, un_s = mk.validate(cv, 'nether', start=(0, 20))
assert rep['spawns'] >= 36 and rep['bad_spawns'] == 0 and rep['unreached_spawns'] == 0, rep

OUT = f"{ROOT}/data/oa/function/maps/nether/tiles"
lines = mk.write_tiles(ROOT, OUT, 'oa:maps/nether/tiles', cv, head=HEAD)
MD = f"{ROOT}/data/oa/function/maps/nether"
mk.write_post(f"{MD}/post.mcfunction", 'oa:br_nether', 'ネザー会場', cv.spawns, PLACES, HEAD)
mk.write_supply_region(f"{MD}/supply_region.mcfunction", [p for p in PLACES if p[2] not in ('砦の廃墟', '見張りの塔')], HEAD)
np.savez_compressed(f"{ROOT}/source/map_nether_target.npz", grid=cv.g, palette=np.array(cv.pal), y0=Y0)
json.dump({'size': [N, N], 'half': HALF, 'y_range': [Y0, TOP], 'seed': SEED, 'chests': cv.chests, 'rich': cv.riches, 'ores': cv.ores,
           'spawn_points': cv.spawns, 'places': PLACES, 'validation': rep}, open(f"{ROOT}/MAP_NETHER_MANIFEST.json", 'w', encoding='utf-8'), ensure_ascii=False)
if PNG: mk.render(cv, PNG, 2)
print(json.dumps({'lines': lines, 'palette': len(cv.pal), 'chests': len(cv.chests), 'rich': len(cv.riches), 'ores': len(cv.ores), 'spawns': len(cv.spawns)}, ensure_ascii=False))
