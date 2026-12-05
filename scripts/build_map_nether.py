#!/usr/bin/env python3
"""OA Battle Royale 1.9.306: ネザーマップ「Infernal Industry（火山工業都市）」（oa:br_nether）。
使い方: py -3 scripts/build_map_nether.py <repo root> [--png 真上.png] [--seed N]

溶岩を動力にした工業都市と、火山・玄武岩の峡谷・真紅と歪んだ森が共存する。
- 中央：巨大溶岩動力施設（溶岩の炉心をガラスで囲んだ塔、中に環状の回廊と階段）
- 北：精錬・鋳造地区（精錬工場・製鉄所・煙突・貯蔵タンク・溶岩処理槽・クレーン）
- 東：発電地区（発電所・冷却塔・変電所）／西：物流地区（線路・倉庫・門型クレーン・コンテナ）
- 南：労働者の居住区（宿舎・食堂・診療所・広場）
- 北西：巨大火山（火口の溶岩湖・観測所・山道・山すそのトンネル）／北東：玄武岩の峡谷（橋・柱）
- 南西：真紅の森（巨大キノコ）／東：歪んだ森／南：巨大化石の発掘現場／南東：崩壊した工場群
溶岩は囲った池・火口・ガラスの中だけ（流れる溶岩は置かない）。
変更前（1.9.305）との比較：独立した建物 36・遮蔽物 348（docs/map-renewal-progress.md）→ それぞれ4倍以上を検査する。
"""
import sys, os, math, json, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mapkit as mk
import citykit as ck
import mapbase as mb
from mapkit import Canvas, HALF, N, OFF, passable, PLAY_HALF
from citykit import Kit, Frame, Pal, building, M
from mapbase import X, Z, smooth, blob, poly_dist, flatten, Ground, level_site, road

T0 = time.time()
ROOT = sys.argv[1]
def arg(name, d=None): return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else d
SEED = int(arg('--seed', 20261206)); PNG = arg('--png')
HEAD = '# 生成: scripts/build_map_nether.py（直接編集しない）'
rng = np.random.default_rng(SEED)
Y0, TOP = -24, 70
cv = Canvas(Y0, TOP)
kit = Kit(cv, rng, 'nether')
PLACES = []
def place(x, z, name, size='small'):
    PLACES.append((x, z, name)); kit.poi(x, z, name, size)
BASE_BUILDINGS, BASE_COVERS = 36, 348

# ====================================================================== 地形
n1 = smooth(60, SEED + 1) * 2 - 1; n2 = smooth(20, SEED + 2) * 2 - 1
Hf = 4 + 2.0 * n1 + 1.0 * n2
VC = (-128, -128); VR = 62
vd = np.hypot(X - VC[0], Z - VC[1])
Hf += np.clip(1 - vd / VR, 0, 1) ** 1.15 * 44
CRATER = vd < 11
Hf = np.where(CRATER, np.minimum(Hf, 36), Hf)
Hf = np.where((vd >= 11) & (vd < 15), np.maximum(Hf, 43), Hf)
CANYON = [(84, -206), (110, -160), (140, -132), (172, -110), (210, -96)]
cd = poly_dist(CANYON)
CAN = cd < 9
Hf = np.where(cd < 14, Hf - np.clip(14 - cd, 0, 5) * 0.6, Hf)
Hf = np.where(CAN, -10 + 0 * Hf, Hf)
Hf = flatten(Hf, -92, -92, 104, 112, 4, 16)
Hf = flatten(Hf, -196, -60, -100, 60, 4, 12)
Hf = flatten(Hf, 108, -70, 196, 38, 4, 10)
H = np.round(Hf).astype(int)
H = np.clip(H, Y0 + 6, TOP - 16)
rn = rng.random((N, N))
top = np.full((N, N), 'minecraft:netherrack', object); sub = np.full((N, N), 'minecraft:netherrack', object)
CRIM = np.hypot(X + 140, Z - 130) < 62; WARP = np.hypot(X - 158, Z - 86) < 44
SOUL = np.hypot(X - 20, Z - 168) < 42
top[CRIM] = 'minecraft:crimson_nylium'; top[WARP] = 'minecraft:warped_nylium'
top[SOUL] = np.where(rn[SOUL] < 0.5, 'minecraft:soul_soil', 'minecraft:soul_sand')
vol = vd < VR
top[vol] = np.where(rn[vol] < 0.5, 'minecraft:basalt[axis=y]', np.where(rn[vol] < 0.8, 'minecraft:blackstone', 'minecraft:magma_block'))
sub[vol] = 'minecraft:basalt[axis=y]'
cm = cd < 14
top[cm] = np.where(rn[cm] < 0.6, 'minecraft:basalt[axis=y]', 'minecraft:smooth_basalt'); sub[cm] = 'minecraft:basalt[axis=y]'
top[(X >= -92) & (X <= 104) & (Z >= -92) & (Z <= 112)] = 'minecraft:blackstone'
G = Ground(cv, H, top, sub, stone='minecraft:netherrack', deep='minecraft:basalt')
for (x, z) in zip(*np.nonzero(CRATER)):
    x, z = int(x) - OFF, int(z) - OFF
    kit.col(x, z, G.h(x, z) + 1, 38, 'minecraft:lava', lock=False)
for (x, z) in zip(*np.nonzero((vd >= 11) & (vd < 12.5))):
    x, z = int(x) - OFF, int(z) - OFF
    kit.put(x, G.h(x, z) + 1, z, 'minecraft:blackstone_wall')
LAVA = CRATER.copy()
kit.claimed[CRATER | CAN | (vd < 13)] = True

# ====================================================================== 材料
P_BLACK = Pal(found='minecraft:blackstone', floor='minecraft:polished_blackstone', wall='minecraft:polished_blackstone_bricks', pillar='minecraft:polished_basalt',
              band='minecraft:chiseled_polished_blackstone', roof='minecraft:nether_brick_stairs', roof_full='minecraft:nether_bricks', roof_slab='minecraft:nether_brick_slab',
              door='iron', glass='minecraft:orange_stained_glass_pane', light='minecraft:shroomlight', stair='minecraft:polished_blackstone_brick_stairs',
              flat='minecraft:polished_blackstone', carpet='minecraft:red_carpet', rail='minecraft:nether_brick_fence')
P_NBRICK = Pal(found='minecraft:blackstone', floor='minecraft:nether_bricks', wall='minecraft:nether_bricks', pillar='minecraft:red_nether_bricks', band='minecraft:red_nether_bricks',
               roof='minecraft:blackstone_stairs', roof_full='minecraft:blackstone', roof_slab='minecraft:blackstone_slab', door='crimson', glass='minecraft:red_stained_glass_pane',
               light='minecraft:lantern[hanging=true]', stair='minecraft:nether_brick_stairs', flat='minecraft:nether_bricks', carpet='minecraft:black_carpet', rail='minecraft:nether_brick_fence')
P_COPPER = Pal(found='minecraft:blackstone', floor='minecraft:polished_deepslate', wall='minecraft:waxed_cut_copper', pillar='minecraft:polished_blackstone_bricks',
               band='minecraft:polished_blackstone_bricks', roof='minecraft:waxed_cut_copper_stairs', roof_full='minecraft:waxed_copper_block', roof_slab='minecraft:waxed_cut_copper_slab',
               door='iron', glass='minecraft:gray_stained_glass_pane', light='minecraft:shroomlight', stair='minecraft:polished_deepslate_stairs', flat='minecraft:waxed_cut_copper', rail='minecraft:iron_bars')
P_IRON = Pal(found='minecraft:blackstone', floor='minecraft:smooth_basalt', wall='minecraft:iron_block', pillar='minecraft:polished_basalt', band='minecraft:polished_blackstone_bricks',
             roof='minecraft:polished_blackstone_brick_stairs', roof_full='minecraft:polished_blackstone_bricks', roof_slab='minecraft:polished_blackstone_brick_slab',
             door='iron', glass='minecraft:orange_stained_glass_pane', light='minecraft:shroomlight', stair='minecraft:polished_blackstone_brick_stairs', flat='minecraft:smooth_basalt', rail='minecraft:iron_bars')
P_DORM = [Pal(found='minecraft:blackstone', floor='minecraft:crimson_planks', wall='minecraft:blackstone', pillar='minecraft:crimson_stem', band='minecraft:stripped_crimson_stem',
              roof='minecraft:crimson_stairs', roof_full='minecraft:crimson_planks', roof_slab='minecraft:crimson_slab', door='crimson', glass='minecraft:orange_stained_glass_pane',
              light='minecraft:lantern[hanging=true]', stair='minecraft:crimson_stairs', carpet='minecraft:red_carpet', rail='minecraft:crimson_fence'),
          Pal(found='minecraft:blackstone', floor='minecraft:warped_planks', wall='minecraft:basalt[axis=y]', pillar='minecraft:warped_stem', band='minecraft:stripped_warped_stem',
              roof='minecraft:warped_stairs', roof_full='minecraft:warped_planks', roof_slab='minecraft:warped_slab', door='warped', glass='minecraft:cyan_stained_glass_pane',
              light='minecraft:soul_lantern[hanging=true]', stair='minecraft:warped_stairs', carpet='minecraft:cyan_carpet', rail='minecraft:warped_fence'),
          Pal(found='minecraft:blackstone', floor='minecraft:spruce_planks', wall='minecraft:red_nether_bricks', pillar='minecraft:polished_blackstone', band='minecraft:polished_blackstone',
              roof='minecraft:deepslate_tile_stairs', roof_full='minecraft:deepslate_tiles', roof_slab='minecraft:deepslate_tile_slab', door='spruce', glass='minecraft:glass_pane',
              light='minecraft:lantern[hanging=true]', stair='minecraft:spruce_stairs', carpet='minecraft:gray_carpet', rail='minecraft:spruce_fence'),
          Pal(found='minecraft:blackstone', floor='minecraft:dark_oak_planks', wall='minecraft:tuff_bricks', pillar='minecraft:polished_tuff', band='minecraft:chiseled_tuff',
              roof='minecraft:tuff_brick_stairs', roof_full='minecraft:tuff_bricks', roof_slab='minecraft:tuff_brick_slab', door='dark_oak', glass='minecraft:orange_stained_glass_pane',
              light='minecraft:lantern[hanging=true]', stair='minecraft:dark_oak_stairs', carpet='minecraft:brown_carpet', rail='minecraft:dark_oak_fence')]

def site_y(x1, z1, x2, z2):
    hs = sorted(G.h(x, z) for x in range(x1, x2 + 1, 2) for z in range(z1, z2 + 1, 2))
    return hs[len(hs) // 2]
def dims(w, d, r): return (w, d) if r % 2 == 0 else (d, w)
def place_building(x0, z0, w, d, r, P, y=None, **kw):
    W, D = dims(w, d, r)
    if not kit.free(x0 - 1, z0 - 1, x0 + W, z0 + D, kw.get('margin', 1), kw.get('edge', 8)): return None
    yy = site_y(x0, z0, x0 + W - 1, z0 + D - 1) if y is None else y
    level_site(kit, G, x0 - 2, z0 - 2, x0 + W + 1, z0 + D + 1, yy, 'minecraft:netherrack', 'minecraft:blackstone', 3)
    f = building(kit, x0, z0, w, d, r, yy, P, **kw)
    if f is None: return None
    for lx in range(w):
        for lz in range(d):
            xx, zz = f.xz(lx, lz); G.H[xx + OFF, zz + OFF] = yy
    return f

ROADMASK = np.zeros((N, N), bool)
def street(pts, width=5, walk=1, lamps=16):
    return road(kit, G, pts, width, walk, asphalt='minecraft:polished_blackstone', line='minecraft:gilded_blackstone', side='minecraft:polished_blackstone_bricks',
                lamps=lamps, lamp_wall='minecraft:polished_blackstone_wall', mark=ROADMASK)

# ====================================================================== 街路
GX = [-88, -48, -8, 32, 72, 104]; GZ = [-88, -48, -8, 32, 72, 108]
for x in GX: street([(x, -88), (x, 108)])
for z in GZ: street([(-88, z), (104, z)])
street([(-88, -8), (-140, -8), (-196, -6)])
street([(104, -8), (150, -12), (196, -12)])
street([(-8, 108), (-6, 150), (10, 186)])
street([(-88, 72), (-120, 96), (-150, 120)], 3, 1)
street([(104, 72), (130, 84), (160, 92)], 3, 1)
street([(104, 108), (130, 140), (160, 170)], 3, 1)
street([(-88, -88), (-100, -100), (-108, -108)], 3, 1)
street([(72, -88), (82, -110), (88, -130)], 3, 1)
street([(-8, -88), (-8, -150), (10, -186)], 3, 1)

CHEST_BUDGET = [160]
def nch(k=1):
    c = max(0, min(k, CHEST_BUDGET[0])); CHEST_BUDGET[0] -= c; return c

# ====================================================================== 工業の部品
def tank(x, z, r=4, h=10, mat='minecraft:waxed_copper_block', band='minecraft:polished_blackstone_bricks', kind='tank', chest=True):
    """貯蔵タンク（円筒、中に入れる。扉は南）。"""
    R = int(math.ceil(r))
    if not kit.reserve(x - R - 1, z - R - 1, x + R + 1, z + R + 2, kind, '貯蔵タンク', 'building', 1, 6): return None
    y = site_y(x - R, z - R, x + R, z + R); level_site(kit, G, x - R - 1, z - R - 1, x + R + 1, z + R + 2, y, 'minecraft:netherrack', 'minecraft:polished_blackstone', 2)
    for dx in range(-R, R + 1):
        for dz in range(-R, R + 1):
            d = math.hypot(dx, dz)
            if d >= r + 0.5: continue
            kit.put(x + dx, y, z + dz, 'minecraft:polished_blackstone')
            if d >= r - 0.5:
                for yy in range(y + 1, y + h + 1): kit.put(x + dx, yy, z + dz, band if (yy - y) % 4 == 0 else mat)
            else:
                kit.col(x + dx, z + dz, y + 1, y + h, 'minecraft:air')
            kit.put(x + dx, y + h + 1, z + dz, 'minecraft:waxed_cut_copper')
    f = Frame(kit, x, y, z + R, 1, 1, 0)
    kit.door(f, 0, 1, 0, 'south', 'iron')
    kit.put(x, y, z + R + 1, 'minecraft:polished_blackstone'); kit.col(x, z + R + 1, y + 1, y + 3, 'minecraft:air')
    kit.put(x, y + h, z, 'minecraft:shroomlight')
    if chest and CHEST_BUDGET[0] > 0 and kit.chest(x, y + 1, z - R + 1, 'south'): nch()
    return y

def chimney(x, z, h=24, mat='minecraft:bricks', kind='chimney'):
    if not kit.reserve(x - 2, z - 2, x + 2, z + 2, kind, '煙突', 'building', 1, 6): return
    y = site_y(x - 2, z - 2, x + 2, z + 2); level_site(kit, G, x - 2, z - 2, x + 2, z + 2, y, 'minecraft:netherrack', 'minecraft:polished_blackstone', 2)
    for yy in range(y + 1, y + h):
        r = 2 if yy < y + 4 else 1
        for dx in range(-2, 3):
            for dz in range(-2, 3):
                if max(abs(dx), abs(dz)) > r: continue
                if max(abs(dx), abs(dz)) == r: kit.put(x + dx, yy, z + dz, mat if (yy // 4) % 3 else 'minecraft:red_nether_bricks')
                else: kit.put(x + dx, yy, z + dz, 'minecraft:air')
    kit.put(x, y + 1, z, 'minecraft:magma_block')

def cooling_tower(x, z, r=8, h=22):
    """冷却塔（双曲線の殻、中は空洞、南に入口）。"""
    R = r + 2
    if not kit.reserve(x - R, z - R, x + R, z + R + 1, 'cooling_tower', '冷却塔', 'building', 1, 6): return
    y = site_y(x - R, z - R, x + R, z + R); level_site(kit, G, x - R, z - R, x + R, z + R + 1, y, 'minecraft:netherrack', 'minecraft:polished_blackstone', 2)
    for yy in range(y + 1, y + h):
        t = (yy - y) / h; rr = r * (0.78 + 0.32 * (2 * t - 1) ** 2)
        for dx in range(-R, R + 1):
            for dz in range(-R, R + 1):
                d = math.hypot(dx, dz)
                if rr - 0.7 <= d < rr + 0.5: kit.put(x + dx, yy, z + dz, 'minecraft:light_gray_concrete' if (yy - y) % 6 else 'minecraft:gray_concrete')
                elif d < rr - 0.7: kit.put(x + dx, yy, z + dz, 'minecraft:air')
    for dx in range(-R, R + 1):
        for dz in range(-R, R + 1):
            if math.hypot(dx, dz) < R - 0.5: cv.put(x + dx, y, z + dz, 'minecraft:polished_blackstone')
    for dz in range(r - 2, R + 1):
        for dx in (0, 1): kit.col(x + dx, z + dz, y + 1, y + 3, 'minecraft:air'); kit.put(x + dx, y, z + dz, 'minecraft:polished_blackstone')
    for dx in (0, 1): kit.clear_need(x + dx, y + 1, z + R)
    kit.put(x, y + 1, z, 'minecraft:magma_block')
    if CHEST_BUDGET[0] > 0 and kit.chest(x - 3, y + 1, z - 3, 'south'): nch()

def gantry_crane(x0, z0, span=18, h=12):
    """門型クレーン（x方向に梁。脚4本、はしご、梁の上の運転室にチェスト）。"""
    x1, z1 = x0 + span, z0 + 3
    if not kit.reserve(x0, z0, x1, z1, 'crane', 'クレーン', 'building', 1, 6): return
    y = site_y(x0, z0, x1, z1)
    for (lx, lz) in ((x0, z0), (x0, z1), (x1, z0), (x1, z1)):
        kit.col(lx, lz, G.h(lx, lz) + 1, y + h, 'minecraft:yellow_concrete')
    for xx in range(x0, x1 + 1):
        for zz in (z0, z1): kit.put(xx, y + h + 1, zz, 'minecraft:yellow_terracotta')
        for zz in (z0 + 1, z0 + 2): kit.put(xx, y + h + 1, zz, 'minecraft:iron_block')
    cx = x0 + span // 2
    for yy in range(y + 4, y + h + 1): kit.put(cx, yy, z0 + 1, 'minecraft:iron_chain[axis=y]')
    kit.put(cx, y + 3, z0 + 1, 'minecraft:anvil[facing=north]')
    # はしご：脚(x0,z0)の東どなり x0+1 の z0-1 側…ではなく、脚の南面に付ける（z0 の脚の南 = z0+1 は梁の下で空いている）
    for yy in range(G.h(x0, z0 + 1) + 1, y + h + 2): kit.put(x0, yy, z0 + 1, 'minecraft:ladder[facing=south,waterlogged=false]')
    # 梁の上：手すり（両側の縁）と運転室の台
    for xx in range(x0, x1 + 1):
        for zz in (z0, z1): kit.put(xx, y + h + 2, zz, 'minecraft:iron_bars')
    for xx in range(x0, x1 + 1):
        for zz in (z0 + 1, z0 + 2): kit.col(xx, zz, y + h + 2, y + h + 4, 'minecraft:air')
    kit.put(x0, y + h + 2, z0, 'minecraft:air')
    if CHEST_BUDGET[0] > 0 and kit.chest(x0 + 4, y + h + 2, z0 + 2, 'north'): nch()

def smelter(x0, z0, w, d, r, name='精錬工場', kind='smelter', p=P_BLACK):
    """精錬工場：高い1階（fh 9）、中は炉の列。"""
    f = place_building(x0, z0, w, d, r, p, floors=1, fh=9, roof='gable', name=name, kind=kind, interior='none', chests=nch(2), win_step=4, back_door=True, edge=6)
    if not f: return None
    for lx in range(4, w - 4, 3):
        for lz in (d // 2 - 2, d // 2 + 1):
            if f.get(lx, 1, lz) != 'minecraft:air' or f.get(lx, 2, lz) != 'minecraft:air': continue
            f.put(lx, 1, lz, 'minecraft:blast_furnace[facing=south,lit=true]' if lz > d // 2 else 'minecraft:blast_furnace[facing=north,lit=true]')
            f.put(lx, 2, lz, 'minecraft:smoker[facing=south,lit=true]' if lx % 2 else 'minecraft:lava_cauldron')
    return f

def control_building(x0, z0, r, name='制御棟', kind='control', floors=3):
    f = place_building(x0, z0, 13, 11, r, P_COPPER, floors=floors, fh=4, roof='terrace', roof_access=True, name=name, kind=kind, interior='office', chests=nch(2), win_step=3, edge=6)
    if f:
        H_ = floors * 4
        if f.get(10, H_ + 1, 8) == 'minecraft:air':
            f.put(10, H_ + 1, 8, 'minecraft:lightning_rod'); kit.post(*f.at(10, H_ + 1, 8))
    return f

DORM_PLANS = [(11, 9, 2, 'gable'), (13, 10, 3, 'gable'), (12, 9, 2, 'hip'), (14, 10, 3, 'terrace'), (11, 9, 2, 'gable'), (12, 11, 3, 'hip')]
def dorm(x0, z0, r, i):
    w, d, fl, rf = DORM_PLANS[i % len(DORM_PLANS)]
    return place_building(x0, z0, w, d, r, P_DORM[i % len(P_DORM)], floors=fl, roof=rf, roof_access=(rf == 'terrace'), name='宿舎', kind='dorm', interior='house', chests=nch(1), edge=6)

SHEDS = [(9, 7, 'gable', 'factory'), (10, 8, 'flat', 'hall'), (9, 8, 'hip', 'shop'), (11, 7, 'gable', 'lab'), (10, 9, 'flat', 'factory'), (8, 7, 'hip', 'hall')]
def shed(x0, z0, r, i, name='作業小屋', kind='shed'):
    p = [P_NBRICK, P_IRON, P_DORM[2], P_DORM[3], P_BLACK, P_DORM[0]][i % 6]
    w, d, rf, it = SHEDS[i % len(SHEDS)]
    return place_building(x0, z0, w, d, r, p, floors=1, fh=5, roof=rf, name=name, kind=kind, interior=it, chests=nch(1), edge=6)

def lava_pool(x1, z1, x2, z2, name='溶岩処理槽'):
    """囲った溶岩の池（縁は塀）。"""
    if not kit.reserve(x1 - 1, z1 - 1, x2 + 1, z2 + 1, 'lava_pool', name, 'building', 1, 6): return
    y = site_y(x1, z1, x2, z2); level_site(kit, G, x1 - 1, z1 - 1, x2 + 1, z2 + 1, y, 'minecraft:netherrack', 'minecraft:polished_blackstone', 2)
    for x in range(x1, x2 + 1):
        for z in range(z1, z2 + 1):
            kit.col(x, z, y - 3, y - 1, 'minecraft:blackstone'); kit.put(x, y, z, 'minecraft:lava')
            LAVA[x + OFF, z + OFF] = True
    for x in range(x1 - 1, x2 + 2):
        for z in range(z1 - 1, z2 + 2):
            if x in (x1 - 1, x2 + 1) or z in (z1 - 1, z2 + 1):
                kit.put(x, y, z, 'minecraft:polished_blackstone_bricks'); kit.put(x, y + 1, z, 'minecraft:polished_blackstone_brick_wall')

def pipe_bridge(ax, az, bx, bz, y):
    """頭上の配管（歩けない高さ、道をふさがない）。"""
    for (x, z) in ck.line4((ax, az), (bx, bz)):
        if all(cv.get(x, y - k, z) == 'minecraft:air' for k in range(0, 5)):
            kit.put(x, y, z, 'minecraft:waxed_copper_block' if (x + z) % 5 else 'minecraft:waxed_cut_copper')

# ====================================================================== 中央：巨大溶岩動力施設
RC = (12, 12)
if kit.reserve(RC[0] - 15, RC[1] - 15, RC[0] + 15, RC[1] + 15, 'reactor', '巨大溶岩動力施設', 'building', 0, 0):
    y = 4; cx, cz = RC
    level_site(kit, G, cx - 16, cz - 16, cx + 16, cz + 16, y, 'minecraft:netherrack', 'minecraft:polished_blackstone_bricks', 1)
    for dx in range(-15, 16):
        for dz in range(-15, 16):
            d = math.hypot(dx, dz)
            if d <= 15: cv.put(cx + dx, y, cz + dz, 'minecraft:polished_blackstone_bricks' if int(d) % 4 else 'minecraft:gilded_blackstone')
    HT = 26
    for yy in range(y + 1, y + HT):
        for dx in range(-9, 10):
            for dz in range(-9, 10):
                d = math.hypot(dx, dz)
                if 7.5 <= d < 8.6:
                    ang = math.degrees(math.atan2(dz, dx)) % 45
                    if yy > y + 4 and 18 < ang < 27 and (yy - y) % 8 not in (0,): kit.put(cx + dx, yy, cz + dz, 'minecraft:orange_stained_glass')
                    else: kit.put(cx + dx, yy, cz + dz, 'minecraft:polished_blackstone_bricks' if (yy - y) % 6 else 'minecraft:chiseled_polished_blackstone')
                elif 2.5 <= d < 3.5: kit.put(cx + dx, yy, cz + dz, 'minecraft:orange_stained_glass')
                elif d < 2.5: kit.put(cx + dx, yy, cz + dz, 'minecraft:lava')
                elif d < 7.5: kit.put(cx + dx, yy, cz + dz, 'minecraft:air')
    for dx in range(-9, 10):
        for dz in range(-9, 10):
            d = math.hypot(dx, dz)
            if d < 8.6: kit.put(cx + dx, y + HT, cz + dz, 'minecraft:polished_blackstone' if d > 3.5 else 'minecraft:orange_stained_glass')
            if d < 3.5: kit.put(cx + dx, y, cz + dz, 'minecraft:magma_block')
    LAVA[cx - 3 + OFF:cx + 4 + OFF, cz - 3 + OFF:cz + 4 + OFF] = True
    # 1.9.308：塔の外壁の4面に「OA」（壁に埋め込む。出っ張らない）。床にも入口側にロゴ
    mb.oa_logo_ring(kit, cx, cz, 9, 4, y + HT - 4, wall_ok=lambda b: 'blackstone' in b or 'glass' in b)
    # 2階の環状の回廊（y+8）。手すりは内側の縁
    for dx in range(-8, 9):
        for dz in range(-8, 9):
            d = math.hypot(dx, dz)
            if 4.5 <= d < 7.5: kit.put(cx + dx, y + 8, cz + dz, 'minecraft:polished_blackstone_brick_slab[type=top,waterlogged=false]')
            elif 3.5 <= d < 4.5: kit.put(cx + dx, y + 8, cz + dz, 'minecraft:polished_blackstone_brick_slab[type=top,waterlogged=false]'); kit.put(cx + dx, y + 9, cz + dz, 'minecraft:iron_bars')
    # 4方向の入口（3マス幅、高さ3）
    for (dx, dz) in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        for k in range(7, 10):
            for o in (-1, 0, 1):
                xx, zz = cx + dx * k + (o if dz else 0), cz + dz * k + (o if dx else 0)
                kit.col(xx, zz, y + 1, y + 3, 'minecraft:air')
        kit.clear_need(cx + dx * 9, y + 1, cz + dz * 9)
    # 階段（東側の内環、北から南へ8段で y+8 へ）。上の回廊の階段の上を空ける
    for i in range(8):
        xx, zz = cx + 6, cz - 4 + i
        kit.put(xx, y + 1 + i, zz, 'minecraft:polished_blackstone_brick_stairs[facing=south,half=bottom,shape=straight,waterlogged=false]')
        kit.col(xx, zz, y + 2 + i, y + 4 + i, 'minecraft:air')
        if i > 0: kit.col(xx, zz, y + 1, y + i, 'minecraft:polished_blackstone_bricks')
        kit.clear_need(xx, y + 2 + i, zz)
    for (x, z, f_) in ((cx - 6, cz - 2, 'east'), (cx + 2, cz - 6, 'south'), (cx - 2, cz + 6, 'north')):
        if kit.chest(x, y + 9, z, f_, rich=True): nch()
    if kit.chest(cx - 6, y + 1, cz + 2, 'east'): nch()
    for (dx, dz) in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        for k in range(10, 14):
            xx, zz = cx + dx * k, cz + dz * k
            kit.put(xx, y + 1, zz, 'minecraft:waxed_copper_block'); kit.put(xx, y + 2, zz, 'minecraft:waxed_cut_copper')
        kit.covers['reactor_pipe'] += 1
    place(cx, cz, '巨大溶岩動力施設', 'large')

# ====================================================================== 街区の中身
def block_rect(i, j): return GX[i] + 5, GZ[j] + 5, GX[i + 1] - 5, GZ[j + 1] - 5
for i in range(5):
    x1, z1, x2, z2 = block_rect(i, 0)
    if i % 2 == 0:
        smelter(x1 + 1, z1 + 1, min(24, x2 - x1 - 8), 14, 0, '精錬工場' if i != 2 else '製鉄所', 'smelter' if i != 2 else 'steelworks', [P_BLACK, P_IRON, P_NBRICK][i % 3])
        chimney(x2 - 3, z1 + 3, 22 + i * 2)
        tank(x1 + 6, z2 - 6, 4, 9)
        shed(x2 - 12, z2 - 9, 0, i, '計量所', 'weigh')
    else:
        tank(x1 + 6, z1 + 6, 5, 12); tank(x1 + 20, z1 + 6, 4, 10, 'minecraft:iron_block')
        shed(x1 + 1, z2 - 9, 0, i, '資材置き場の小屋', 'storehouse')
        chimney(x2 - 3, z2 - 3, 20)
place(-28, -68, '精錬地区', 'large')
for i in range(5):
    x1, z1, x2, z2 = block_rect(i, 1)
    if i in (0, 4):
        smelter(x1 + 1, z1 + 1, min(24, x2 - x1 - 2), 13, 0, '鋳造所', 'foundry', P_COPPER)
        lava_pool(x1 + 3, z2 - 7, x1 + 12, z2 - 3)
        shed(x2 - 11, z2 - 9, 0, i + 2, '型置き場', 'moulds')
    elif i == 1:
        control_building(x1 + 1, z1 + 1, 0, '研究棟', 'lab', 2)
        tank(x2 - 7, z1 + 7, 4, 11); shed(x2 - 11, z2 - 8, 0, 1, 'ポンプ小屋', 'pump')
    elif i == 2:
        shed(x1 + 1, z1 + 1, 0, 2, '資材倉庫', 'storehouse'); shed(x1 + 15, z1 + 1, 0, 3, '工具小屋', 'tools')
        gantry_crane(x1 + 2, z2 - 6, 24, 11)
    else:
        dorm(x1 + 1, z1 + 1, 0, 3); shed(x1 + 18, z1 + 1, 0, 4, '詰所', 'guard'); tank(x2 - 7, z2 - 7, 4, 9)
place(-28, -28, '鋳造地区', 'medium')
x1, z1, x2, z2 = block_rect(0, 2); control_building(x1 + 2, z1 + 2, 1, '中央制御棟', 'control', 4); shed(x1 + 16, z2 - 8, 0, 0, '詰所', 'guard')
x1, z1, x2, z2 = block_rect(1, 2); smelter(x1 + 1, z1 + 2, 26, 13, 0, 'タービン棟', 'turbine', P_IRON)
x1, z1, x2, z2 = block_rect(3, 2); smelter(x1 + 1, z1 + 2, 26, 13, 0, '発電機棟', 'generator', P_COPPER)
x1, z1, x2, z2 = block_rect(4, 2); control_building(x1 + 2, z1 + 2, 3, '変電制御棟', 'control', 3); tank(x2 - 7, z2 - 7, 4, 9)
for (ax, az, bx, bz) in ((-4, 12, -12, 12), (28, 12, 36, 12)): pipe_bridge(ax, az, bx, bz, 14)
dcount = 0
for j in (3, 4):
    for i in range(5):
        x1, z1, x2, z2 = block_rect(i, j)
        if (i, j) == (2, 3):
            place_building(x1 + 2, z1 + 2, 18, 12, 0, P_NBRICK, floors=2, fh=5, roof='hip', name='食堂', kind='canteen', interior='shop', chests=nch(2), edge=6)
            place_building(x1 + 2, z2 - 10, 14, 10, 0, P_DORM[2], floors=2, roof='terrace', roof_access=True, name='診療所', kind='clinic', interior='lab', chests=nch(1), edge=6)
            continue
        if (i, j) == (2, 4):
            cxx, czz = (x1 + x2) // 2, (z1 + z2) // 2
            if kit.reserve(cxx - 3, czz - 3, cxx + 3, czz + 3, 'monument', '広場の炎', 'cover', 0, 6):
                kit.box(cxx - 2, 5, czz - 2, cxx + 2, 5, czz + 2, 'minecraft:polished_blackstone_bricks')
                kit.box(cxx - 1, 6, czz - 1, cxx + 1, 9, czz + 1, 'minecraft:orange_stained_glass'); kit.put(cxx, 7, czz, 'minecraft:lava')
                LAVA[cxx - 1 + OFF:cxx + 2 + OFF, czz - 1 + OFF:czz + 2 + OFF] = True
            for (ox, oz) in ((-11, -8), (5, -8), (-11, 8), (5, 8)):
                mb.low_wall(kit, G, cxx + ox, czz + oz, 6, 'x', 'minecraft:polished_blackstone_bricks', 'minecraft:polished_blackstone_brick_slab', 'planter')
            place(cxx, czz, '労働者の広場', 'small')
            continue
        xs = x1 + 1
        while xs + 11 <= x2:
            dorm(xs, z1 + 1, 0, dcount); dcount += 1
            dorm(xs, z2 - 10, 2, dcount); dcount += 1
            xs += 15
place(12, 70, '労働者の居住区', 'large')

# ====================================================================== 西：物流地区
for x in range(-196, -96):
    for z in (-26, -22):
        if not kit.claimed[x + OFF, z + OFF]:
            cv.put(x, G.h(x, z), z, 'minecraft:gravel'); kit.put(x, G.h(x, z) + 1, z, 'minecraft:rail[shape=east_west,waterlogged=false]')
            kit.claimed[x + OFF, z + OFF] = True
for i, (x0, z0) in enumerate(((-190, -58), (-162, -58), (-134, -58), (-190, 10), (-162, 10), (-134, 10))):
    f = place_building(x0, z0, 22, 14, 0 if z0 < 0 else 2, [P_IRON, P_NBRICK, P_COPPER][i % 3], floors=1, fh=7, roof='gable', name='倉庫', kind='warehouse', interior='none', chests=nch(2), win_step=5, back_door=True, edge=6)
    if f:
        for lx in range(3, 19, 4):
            for lz in range(2, 11):
                if lz in (5, 6, 7, 8): continue
                if f.get(lx, 1, lz) == 'minecraft:air' and f.get(lx, 2, lz) == 'minecraft:air':
                    f.put(lx, 1, lz, 'minecraft:barrel[facing=up,open=false]'); f.put(lx, 2, lz, 'minecraft:barrel[facing=up,open=false]' if lz % 2 else 'minecraft:crimson_planks')
gantry_crane(-186, -19, 24, 12); gantry_crane(-150, -19, 24, 12)
for k in range(14):
    x0, z0 = -192 + (k % 7) * 13, 34 + (k // 7) * 9
    f = mb.container(kit, G, x0, z0, 'x', ['red', 'black', 'gray', 'orange', 'brown'][k % 5], stack=1)
    if f and k % 3 == 1 and CHEST_BUDGET[0] > 0:
        xx, yy, zz = f.at(2, 1, 1)
        if kit.chest(xx, yy, zz, f.dir('east')): nch()
place(-150, 0, '物流地区', 'large')

# ====================================================================== 東：発電地区
cooling_tower(132, -52, 9, 24); cooling_tower(168, -52, 8, 21)
smelter(116, -26, 28, 14, 0, '発電所', 'power_plant', P_COPPER)
control_building(150, -28, 0, '発電所の制御棟', 'control', 3)
if kit.reserve(170, -30, 192, -8, 'substation', '変電所', 'building', 1, 6):
    y = site_y(170, -30, 192, -8); level_site(kit, G, 170, -30, 192, -8, y, 'minecraft:netherrack', 'minecraft:gravel', 2)
    kit.fence_line([(170, -30), (192, -30), (192, -8), (170, -8), (170, -30)], lambda x, z: y + 1, 'minecraft:iron_bars', 2)
    for zz in (-20, -19):
        for yy in (y + 1, y + 2): kit.put(170, yy, zz, 'minecraft:air')
    for gx in range(174, 190, 6):
        for gz in range(-26, -11, 6):
            kit.box(gx, y + 1, gz, gx + 2, y + 3, gz + 1, 'minecraft:iron_block'); kit.put(gx + 1, y + 4, gz, 'minecraft:lightning_rod'); kit.post(gx + 1, y + 4, gz)
            kit.covers['transformer'] += 1
    if kit.chest(181, y + 1, -17, 'north'): nch()
    place(181, -19, '変電所', 'small')
for i in range(4): tank(124 + i * 18, 20, 4, 10 + (i % 2) * 3)
place(150, -20, '発電地区', 'large')

# ====================================================================== 北西：巨大火山
street([(-108, -108), (-114, -112), (-120, -106), (-126, -110)], 3, 1, 10)
OB = place_building(VC[0] - 6, VC[1] + 17, 13, 11, 0, P_BLACK, floors=2, fh=4, roof='terrace', roof_access=True, name='火山観測所', kind='observatory', interior='lab', chests=nch(2), rich=True, edge=6)
TZ = -86
for x in range(-196, -96):
    if G.h(x, TZ) > 9 and not kit.claimed[x + OFF, TZ + OFF]:
        for z in range(TZ - 2, TZ + 3):
            kit.col(x, z, 5, 8, 'minecraft:air'); kit.put(x, 4, z, 'minecraft:polished_blackstone_bricks')
            if z in (TZ - 2, TZ + 2): kit.col(x, z, 5, 8, 'minecraft:polished_blackstone_bricks')
            kit.put(x, 9, z, 'minecraft:polished_blackstone_bricks')
        if x % 8 == 0: kit.put(x, 8, TZ, 'minecraft:shroomlight')
        for z in range(TZ - 1, TZ + 2): kit.claimed[x + OFF, z + OFF] = True
place(VC[0], VC[1], '巨大火山', 'large')
shed(-86, -150, 3, 0, '採掘基地', 'mine_base'); shed(-70, -132, 0, 1, '火山の監視小屋', 'watch'); shed(-170, -70, 0, 2, '山すその小屋', 'hut')

# ====================================================================== 北東：玄武岩の峡谷
TOPH = lambda x, z: G.h(x, z) if cv.inb(x, z) and not CAN[x + OFF, z + OFF] else None
side = (Z - (-160 + (X - 110) * 0.85))
landN = ~CAN & (cd < 26) & (side < 0); landS = ~CAN & (cd < 26) & (side > 0)
nb_ok = 0
kit.claimed[CAN] = False
for k, ((ax_, az_), (bx_, bz_)) in enumerate(zip(CANYON[:-1], CANYON[1:])):
    for t_ in ((0.5,) if k in (0, 3) else (0.35, 0.75)):
        mx, mz = ax_ + (bx_ - ax_) * t_, az_ + (bz_ - az_) * t_
        L = math.hypot(bx_ - ax_, bz_ - az_); nx, nz = -(bz_ - az_) / L, (bx_ - ax_) / L
        if not (-PLAY_HALF + 14 < mx < PLAY_HALF - 14 and -PLAY_HALF + 14 < mz < PLAY_HALF - 14): continue
        ca = (int(round(mx - nx * 17)), int(round(mz - nz * 17))); cb = (int(round(mx + nx * 17)), int(round(mz + nz * 17)))
        A, B = (landN, landS) if side[ca[0] + OFF, ca[1] + OFF] < 0 else (landS, landN)
        r_ = ck.bridge_between(kit, A, B, ca, cb, TOPH, 3, ['iron', 'nether'][nb_ok % 2])
        nb_ok += 1 if r_ else 0
kit.claimed[CAN] = True
print('canyon bridges', nb_ok)
# 谷底から上がるはしご（谷の両側の壁、ところどころ）
lad = 0
for (x, z) in zip(*np.nonzero(CAN & (cd > 7.5))):
    x, z = int(x) - OFF, int(z) - OFF
    if (x * 7 + z * 3) % 23: continue
    for (dx, dz, face) in ((1, 0, 'west'), (-1, 0, 'east'), (0, 1, 'north'), (0, -1, 'south')):
        if cv.inb(x + dx, z + dz) and not CAN[x + dx + OFF, z + dz + OFF]:
            yt = G.h(x + dx, z + dz)
            if yt <= G.h(x, z) + 3: break
            for yy in range(G.h(x, z) + 1, yt + 1): kit.put(x, yy, z, f'minecraft:ladder[facing={face},waterlogged=false]')
            lad += 1; break
for t in range(400):
    x, z = int(rng.integers(84, 200)), int(rng.integers(-200, -88))
    if not CAN[x + OFF, z + OFF] or cd[x + OFF, z + OFF] > 6: continue
    y = G.h(x, z); h = int(rng.integers(3, 8))
    if any('ladder' in cv.get(x + a, y + 1, z + b) for a in (-1, 0, 1) for b in (-1, 0, 1)): continue
    kit.col(x, z, y + 1, y + h, 'minecraft:basalt[axis=y]')
    kit.covers['basalt_pillar'] += 1
place(140, -140, '玄武岩の峡谷', 'medium')

# ====================================================================== 南西：真紅の森・東：歪んだ森
def huge_fungus(x, z, kind='crimson', h=None):
    if kit.claimed[x - 4 + OFF:x + 6 + OFF, z - 4 + OFF:z + 6 + OFF].any(): return False
    y = G.h(x, z); h = h or int(rng.integers(9, 15))
    stem = f'minecraft:{kind}_stem[axis=y]'; cap = 'minecraft:nether_wart_block' if kind == 'crimson' else 'minecraft:warped_wart_block'
    for yy in range(y + 1, y + h + 1):
        for (dx, dz) in ((0, 0), (1, 0), (0, 1), (1, 1)): kit.soft_put(x + dx, yy, z + dz, stem)
    R = 4 + h // 5
    for dy in range(0, 3):
        rr = R - dy
        for dx in range(-rr, rr + 2):
            for dz in range(-rr, rr + 2):
                d = math.hypot(dx - 0.5, dz - 0.5)
                if d <= rr and (dy > 0 or d > rr - 1.5): kit.soft_put(x + dx, y + h + dy, z + dz, cap if rng.random() > 0.06 else 'minecraft:shroomlight')
    return True
for i, (x, z) in enumerate(((-150, 108), (-118, 150), (-170, 160), (-100, 122))): shed(x, z, i, i, '森の番小屋' if i % 2 else '採集小屋', 'forest_hut')
for i, (x, z) in enumerate(((150, 66), (172, 104), (128, 108))): shed(x, z, i, i + 1, '歪んだ森の研究所' if i == 0 else '採集小屋', 'forest_hut')
for t in range(700):
    x, z = int(rng.integers(-196, -80)), int(rng.integers(70, 196))
    if not CRIM[x + OFF, z + OFF]: continue
    if rng.random() < 0.14: huge_fungus(x, z, 'crimson')
    else: mb.tree(kit, G, x, z, 'crimson', int(rng.integers(5, 8)))
for t in range(420):
    x, z = int(rng.integers(112, 200)), int(rng.integers(42, 132))
    if not WARP[x + OFF, z + OFF]: continue
    if rng.random() < 0.14: huge_fungus(x, z, 'warped')
    else: mb.tree(kit, G, x, z, 'warped', int(rng.integers(5, 8)))
place(-140, 130, '真紅の森', 'medium'); place(158, 88, '歪んだ森', 'medium')

# ====================================================================== 南：巨大化石の発掘現場
FC = (24, 160)
if kit.reserve(FC[0] - 28, FC[1] - 10, FC[0] + 36, FC[1] + 10, 'fossil', '巨大化石', 'area', 1, 8):
    for i in range(-26, 27):
        x = FC[0] + i; z = FC[1] + int(round(3 * math.sin(i / 8)))
        y = G.h(x, z) + 1 + int(round(3 * math.cos(i / 26 * math.pi / 2)))
        kit.put(x, y, z, 'minecraft:bone_block[axis=x]'); kit.put(x, y + 1, z, 'minecraft:bone_block[axis=x]')
        kit.col(x, z, G.h(x, z) + 1, y - 1, 'minecraft:bone_block[axis=y]') if i % 9 == 0 else None
        if i % 5 == 0 and abs(i) < 22:
            for s in (-1, 1):
                for k in range(1, 8):
                    zz = z + s * k
                    yy = G.h(x, zz) + 1 + int(round(5 * math.sin(k / 8 * math.pi)))
                    kit.put(x, yy, zz, 'minecraft:bone_block[axis=y]')
            kit.covers['fossil_rib'] += 1
    sx, sz = FC[0] + 28, FC[1]
    base = G.h(sx + 3, sz)
    for dx in range(0, 7):
        for dz in range(-3, 4):
            for dy in range(0, 5):
                e = (dx - 3) ** 2 / 9 + dz * dz / 9 + (dy - 2) ** 2 / 6
                if e <= 1 and not e < 0.45 and not (dx == 6 and abs(dz) <= 1 and 1 <= dy <= 2):
                    kit.put(sx + dx, base + 1 + dy, sz + dz, 'minecraft:bone_block[axis=y]')
    kit.covers['fossil_skull'] += 1
for i, (x, z) in enumerate(((-16, 140), (50, 140), (-4, 180), (40, 182))): shed(x, z, i, i + 3, '発掘の作業小屋' if i < 2 else '調査小屋', 'dig_hut')
place(FC[0], FC[1], '巨大化石', 'medium')

# ====================================================================== 南東：崩壊した工場群
def ruin(x0, z0, w, d):
    if not kit.reserve(x0, z0, x0 + w - 1, z0 + d - 1, 'ruin', '崩壊した工場', 'building', 1, 8): return
    y = site_y(x0, z0, x0 + w - 1, z0 + d - 1); level_site(kit, G, x0, z0, x0 + w - 1, z0 + d - 1, y, 'minecraft:netherrack', 'minecraft:blackstone', 2)
    for x in range(x0, x0 + w):
        for z in range(z0, z0 + d):
            cv.put(x, y, z, 'minecraft:polished_blackstone' if rng.random() < 0.7 else 'minecraft:cracked_polished_blackstone_bricks')
            if x in (x0, x0 + w - 1) or z in (z0, z0 + d - 1):
                gap = (x - x0) % 6 in (2, 3) or (z - z0) % 6 in (2, 3)
                hh = int(max(1, 3 + 2 * math.sin((x + z) * 0.7) + rng.integers(-1, 2)))
                if not gap:
                    for yy in range(y + 1, y + 1 + hh): kit.put(x, yy, z, 'minecraft:cracked_polished_blackstone_bricks' if rng.random() < 0.5 else 'minecraft:polished_blackstone_bricks')
    for k in range(3):
        rx, rz = x0 + 3 + int(rng.integers(0, w - 6)), z0 + 3 + int(rng.integers(0, d - 6))
        if cv.get(rx, y + 1, rz) == 'minecraft:air': kit.put(rx, y + 1, rz, 'minecraft:blackstone'); kit.put(rx + 1, y + 1, rz, 'minecraft:blackstone_slab')
    kit.covers['rubble'] += 3
    for t in range(12):
        cx_, cz_ = x0 + 2 + int(rng.integers(0, w - 4)), z0 + 2 + int(rng.integers(0, d - 4))
        if CHEST_BUDGET[0] > 0 and kit.chest(cx_, y + 1, cz_, ['north', 'south', 'east', 'west'][t % 4]): nch(); break
for (x, z, w, d) in ((124, 142, 18, 14), (150, 134, 16, 18), (176, 152, 16, 14), (128, 168, 20, 14), (160, 174, 14, 14), (112, 186, 12, 10)):
    ruin(x, z, w, d)
for (x, z) in ((154, 160), (180, 132)):
    if kit.reserve(x - 3, z - 7, x + 3, z + 7, 'fallen_tank', '倒れたタンク', 'cover', 1, 8):
        y = G.h(x, z)
        for dz in range(-6, 7):
            for dx in range(-2, 3):
                for dy in range(0, 5):
                    r2 = dx * dx + (dy - 2) ** 2
                    if r2 in (4, 5) or (abs(dz) == 6 and r2 <= 5): kit.put(x + dx, y + 1 + dy, z + dz, 'minecraft:waxed_oxidized_copper' if rng.random() < .6 else 'minecraft:waxed_weathered_copper')
place(150, 160, '崩壊した工場群', 'medium')

# ====================================================================== 外れの小さな探索地点
OUTPOSTS = [((-190, -100), '見張りの塔'), ((-60, -186), '溶岩の採掘場'), ((40, -170), '燃料庫'), ((-30, -140), '検問所'), ((50, -128), 'ポンプ小屋'),
            ((-190, 80), '見張りの塔'), ((-60, 150), '補給所'), ((80, 140), '発掘の倉庫'), ((186, 56), '見張りの塔'), ((110, -100), '峡谷の詰所'),
            ((-120, 186), '巡回小屋'), ((184, 184), '見張りの塔'), ((-180, 186), '番小屋'), ((70, 184), '崩れた祠'), ((60, -186), '峡谷の見張り台'),
            ((-40, -110), '燃料の中継所'), ((-190, 130), '森の見張り台'), ((84, 60), '溶岩井戸'), ((-60, 186), '南の倉庫'), ((190, 0), '東の詰所')]
for i, ((x, z), name) in enumerate(OUTPOSTS):
    ok = False
    for (dx, dz) in ((0, 0), (8, 0), (-8, 0), (0, 8), (0, -8), (10, 10), (-10, -10), (10, -10), (-10, 10), (16, 0), (0, 16), (-16, 0), (0, -16)):
        xx, zz = x + dx, z + dz
        if not (-PLAY_HALF + 10 <= xx <= PLAY_HALF - 20 and -PLAY_HALF + 10 <= zz <= PLAY_HALF - 20): continue
        if '見張り' in name:
            f = place_building(xx, zz, 9, 9, i % 4, P_BLACK, floors=3, fh=4, roof='terrace', roof_access=True, name=name, kind='watchtower', interior='none', chests=nch(1), edge=8)
        else:
            f = shed(xx, zz, i % 4, i, name, 'outpost')
        if f: ok = True; break
    if ok: place(x, z, name, 'small')

# ====================================================================== 街の外の作業場の集まり（小屋・タンク・煙突・見張り台・宿舎を作るたびに違う組み合わせで）
def cluster(cx, cz, rad, n, name, size='medium', kinds=('shed', 'shed', 'tank', 'chimney', 'dorm', 'tower')):
    got = 0; tries = 0; i0 = int(abs(cx * 7 + cz * 13)) % 6
    while got < n and tries < n * 30:
        tries += 1
        a = rng.random() * 2 * math.pi; rr = rad * math.sqrt(rng.random())
        x, z = int(cx + rr * math.cos(a)), int(cz + rr * math.sin(a))
        if not (-PLAY_HALF + 10 <= x <= PLAY_HALF - 22 and -PLAY_HALF + 10 <= z <= PLAY_HALF - 22): continue
        if LAVA[x + OFF, z + OFF] or CAN[x + OFF, z + OFF]: continue
        k = kinds[(got + i0 + tries) % len(kinds)]; i = got + i0
        if k == 'shed': ok = shed(x, z, i % 4, i, name if got == 0 else ['作業小屋', '倉庫', '燃料庫', '休憩所', '工具小屋', '発電小屋'][i % 6], 'workshop')
        elif k == 'tank': ok = tank(x, z, 3 + (i % 2), 8 + (i % 3) * 2, ['minecraft:waxed_copper_block', 'minecraft:iron_block', 'minecraft:waxed_exposed_copper'][i % 3]) is not None
        elif k == 'chimney': ok = chimney(x, z, 16 + (i % 3) * 3) is not False and kit.buildings.get('chimney', 0) > 0
        elif k == 'dorm': ok = dorm(x, z, i % 4, i)
        else: ok = place_building(x, z, 9, 9, i % 4, [P_BLACK, P_NBRICK][i % 2], floors=3, fh=4, roof='terrace', roof_access=True, name='見張り台', kind='watchtower', interior='none', chests=nch(1), edge=10)
        if ok: got += 1
    if got: place(cx, cz, name, size)
    return got
_b0 = sum(kit.buildings.values())
for (cx, cz, name, n) in ((10, -150, '北の採掘場', 10), (-60, -150, '溶岩の掘削場', 7), (50, -112, '燃料の集積所', 5), (-150, 60, '物流の南の集落', 6),
                          (-40, 140, '南西の作業場', 7), (80, 160, '発掘隊の宿営地', 7), (-70, 100, '居住区の西の長屋', 5), (60, 120, '居住区の南の倉庫街', 5), (186, 130, '東の見張りの集落', 4), (-180, -150, '火山の西の村', 6),
                          (120, -80, '峡谷の採掘基地', 5), (190, 40, '発電所の社宅', 4), (-120, 190, '真紅の森の南の小屋', 3), (140, 190, '廃工場の外れ', 4)):
    cluster(cx, cz, 24, n, name, 'small')
print('clusters added', sum(kit.buildings.values()) - _b0)

# ====================================================================== 遮蔽物
def scatter(fn, n, area, tries=8000):
    c = 0; t = 0
    while c < n and t < tries:
        t += 1; x, z = int(rng.integers(-PLAY_HALF + 8, PLAY_HALF - 8)), int(rng.integers(-PLAY_HALF + 8, PLAY_HALF - 8))
        if not area(x, z) or LAVA[x + OFF, z + OFF] or CAN[x + OFF, z + OFF]: continue
        if fn(x, z): c += 1
    return c
CITY = lambda x, z: -92 <= x <= 104 and -92 <= z <= 112
WILD = lambda x, z: not CITY(x, z)
scatter(lambda x, z: mb.crates(kit, G, x, z, None, ['minecraft:barrel[facing=up,open=false]', 'minecraft:crimson_planks', 'minecraft:warped_planks'][int(rng.integers(0, 3))], 'crates'), 220, CITY)
scatter(lambda x, z: mb.pipe_run(kit, G, x, z, int(rng.integers(5, 10)), ['x', 'z'][int(rng.integers(0, 2))], ['minecraft:waxed_copper_block', 'minecraft:iron_block', 'minecraft:waxed_exposed_copper'][int(rng.integers(0, 3))]), 130, CITY)
scatter(lambda x, z: mb.low_wall(kit, G, x, z, int(rng.integers(4, 8)), ['x', 'z'][int(rng.integers(0, 2))], 'minecraft:polished_blackstone_bricks', 'minecraft:polished_blackstone_brick_slab', 'low_wall'), 140, CITY)
def machine(x, z):
    if not mb._fp(kit, x, z, x + 1, z + 1, 'machine', 1): return False
    y = max(G.h(x + a, z + b) for a in range(2) for b in range(2)) + 1
    for a in range(2):
        for b in range(2): kit.col(x + a, z + b, G.h(x + a, z + b) + 1, y - 1, 'minecraft:polished_blackstone')
    kit.col(x, z, y, y + 1, 'minecraft:blast_furnace[facing=south,lit=true]'); kit.put(x + 1, y, z, 'minecraft:iron_block'); kit.put(x + 1, y + 1, z, 'minecraft:hopper[facing=down,enabled=true]')
    kit.put(x, y, z + 1, 'minecraft:smoker[facing=south,lit=false]'); kit.col(x + 1, z + 1, y, y + 1, 'minecraft:waxed_copper_block')
    return True
scatter(machine, 150, CITY)
def stack(x, z):
    if not mb._fp(kit, x, z, x + 2, z + 1, 'material_stack', 1): return False
    y = max(G.h(x + a, z + b) for a in range(3) for b in range(2)) + 1
    m = ['minecraft:iron_block', 'minecraft:waxed_cut_copper', 'minecraft:polished_basalt[axis=x]', 'minecraft:stripped_crimson_stem[axis=x]'][int(rng.integers(0, 4))]
    for a in range(3):
        for b in range(2): kit.col(x + a, z + b, G.h(x + a, z + b) + 1, y + (1 if a < 2 else 0), m)
    return True
scatter(stack, 130, lambda x, z: True)
def cart(x, z):
    if not mb._fp(kit, x, z, x + 1, z, 'ore_cart', 1): return False
    y = max(G.h(x, z), G.h(x + 1, z)) + 1
    kit.col(x, z, G.h(x, z) + 1, y, 'minecraft:barrel[facing=up,open=false]'); kit.col(x + 1, z, G.h(x + 1, z) + 1, y, 'minecraft:blackstone')
    kit.put(x + 1, y + 1, z, 'minecraft:magma_block')
    return True
scatter(cart, 70, lambda x, z: True)
scatter(lambda x, z: mb.boulder(kit, G, x, z, 1.6 + rng.random() * 1.6, ('soul_soil', 'basalt', 'blackstone') if SOUL[x + OFF, z + OFF] else ('blackstone', 'basalt', 'netherrack', 'gilded_blackstone'), 'rock',
                                ore=((1 if rng.random() < .5 else 3), 2) if rng.random() < 0.3 else None), 240, WILD)
def basalt_pillar(x, z):
    if not mb._fp(kit, x, z, x + 1, z + 1, 'basalt_pillar', 1): return False
    y = G.h(x, z); h = int(rng.integers(3, 8))
    for (a, b) in ((0, 0), (1, 0), (0, 1), (1, 1)):
        if (a, b) == (0, 0) or rng.random() < 0.8: kit.col(x + a, z + b, G.h(x + a, z + b) + 1, y + h - int(rng.integers(0, 3)), 'minecraft:basalt[axis=y]')
    return True
scatter(basalt_pillar, 180, lambda x, z: WILD(x, z) and not CRIM[x + OFF, z + OFF] and not WARP[x + OFF, z + OFF])
def bones(x, z):
    if not mb._fp(kit, x, z, x + 3, z, 'bones', 1): return False
    for a in range(4): kit.put(x + a, G.h(x + a, z) + 1, z, 'minecraft:bone_block[axis=x]')
    kit.put(x + 1, G.h(x + 1, z) + 2, z, 'minecraft:bone_block[axis=y]')
    return True
scatter(bones, 70, WILD)
scatter(lambda x, z: mb.low_wall(kit, G, x, z, int(rng.integers(3, 7)), ['x', 'z'][int(rng.integers(0, 2))], 'minecraft:cracked_nether_bricks', 'minecraft:nether_brick_slab', 'ruin_wall'), 100, WILD)
scatter(lambda x, z: mb.crates(kit, G, x, z, None, 'minecraft:barrel[facing=up,open=false]', 'crates'), 100, WILD)
def barricade(x, z):
    ax = ['x', 'z'][int(rng.integers(0, 2))]; L = int(rng.integers(4, 7))
    x2, z2 = (x + L - 1, z) if ax == 'x' else (x, z + L - 1)
    if not mb._fp(kit, x, z, x2, z2, 'barricade', 1): return False
    for i in range(L):
        cx_, cz_ = (x + i, z) if ax == 'x' else (x, z + i)
        y = G.h(cx_, cz_) + 1
        kit.put(cx_, y, cz_, 'minecraft:polished_blackstone_bricks' if i % 3 else 'minecraft:iron_block')
        kit.put(cx_, y + 1, cz_, 'minecraft:polished_blackstone_brick_wall' if i % 3 else 'minecraft:iron_block')
    return True
scatter(barricade, 120, lambda x, z: True)
def vent(x, z):
    if not mb._fp(kit, x - 1, z - 1, x + 1, z + 1, 'magma_vent', 1): return False
    y = max(G.h(x + a, z + b) for a in (-1, 0, 1) for b in (-1, 0, 1))
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            kit.col(x + a, z + b, G.h(x + a, z + b) + 1, y + (1 if (a or b) else 0), 'minecraft:blackstone' if (a or b) else 'minecraft:magma_block')
    kit.put(x, y + 1, z, 'minecraft:magma_block')
    return True
scatter(vent, 90, WILD)
scatter(lambda x, z: mb.boulder(kit, G, x, z, 1.4 + rng.random(), ('basalt', 'blackstone', 'netherrack'), 'rock'), 160, WILD)
for t in range(1500):
    x, z = int(rng.integers(-HALF, HALF + 1)), int(rng.integers(-HALF, HALF + 1))
    y = G.h(x, z)
    if not kit.claimed[x + OFF, z + OFF] and cv.get(x, y + 1, z) == 'minecraft:air' and 'nylium' in cv.get(x, y, z):
        cv.put(x, y + 1, z, ['minecraft:crimson_roots', 'minecraft:warped_roots', 'minecraft:nether_sprouts', 'minecraft:crimson_fungus'][int(rng.integers(0, 4))])

# ====================================================================== チェスト・鉱石・開始地点
CHEST_SEP = [18]   # 1.9.307：野外のチェストどうしの間隔（『チェストが多い』地点のまわりでは半分）
def ground_chest(x, z):
    y = G.h(x, z)
    if kit.claimed[x - 1 + OFF:x + 2 + OFF, z - 1 + OFF:z + 2 + OFF].any() or LAVA[x + OFF, z + OFF] or CAN[x + OFF, z + OFF]: return False
    if any(abs(x - c[0]) + abs(z - c[2]) < CHEST_SEP[0] for c in cv.chests + cv.riches): return False
    if cv.get(x, y + 1, z) != 'minecraft:air' or not cv.solid(x, y, z): return False
    face = ['north', 'south', 'east', 'west'][int(rng.integers(0, 4))]
    if not kit.chest(x, y + 1, z, face): return False
    kit.claimed[x - 1 + OFF:x + 2 + OFF, z - 1 + OFF:z + 2 + OFF] = True
    bx_, bz_ = {'north': (0, 1), 'south': (0, -1), 'east': (-1, 0), 'west': (1, 0)}[face]
    if cv.get(x + bx_, y + 1, z + bz_) == 'minecraft:air': kit.put(x + bx_, y + 1, z + bz_, 'minecraft:barrel[facing=up,open=false]')
    return True
# 1.9.307：大きな地点の役割（鉱石が多い・チェストが多い）。チェストが多い地点のまわりに先に置く
kit.roles = mb.landmark_roles(kit)
mb.bias_chests(kit, kit.roles, ground_chest, CHEST_SEP)
t = 0
while len(cv.chests) + len(cv.riches) < 165 and t < 30000:
    t += 1; ground_chest(int(rng.integers(-186, 187)), int(rng.integers(-186, 187)))
mb.pick_riches(kit, kit.roles, 12)   # 1.9.307：9→12。チェストが多い地点の近くから優先
mb.ore_veins(kit, G, 160, lambda x, z: not LAVA[x + OFF, z + OFF], kit.roles, kinds=(1, 3))   # 1.9.307：鉱脈（かたまり）で、鉱石が多い地点に偏らせる
cands = mb.spawn_candidates(kit, G, lambda x, z: not LAVA[x + OFF, z + OFF] and not CAN[x + OFF, z + OFF] and vd[x + OFF, z + OFF] > 18, step=5)
cands = [c for c in cands if mb.near_chest(cv, c, 40)]   # 1.9.307：近くにチェストがある候補から選ぶ（選んだあとで落とすと20か所に届かない）
sp = kit.pick_spawns(cands, n=20, min_sep=34, center_avoid=50)
cv.spawns = [p for p in sp if mb.near_chest(cv, p, 40)]
print('spawn candidates', len(cands), 'chosen', len(cv.spawns))

nb = sum(kit.buildings.values()); nc = sum(kit.covers.values())
DENS = {'buildings': nb, 'base_buildings': BASE_BUILDINGS, 'ratio_b': round(nb / BASE_BUILDINGS, 2), 'covers': nc, 'base_covers': BASE_COVERS, 'ratio_c': round(nc / BASE_COVERS, 2)}
print(json.dumps(DENS, ensure_ascii=False))
json.dump(DENS, open(f"{ROOT}/work/renewal/nether_density.json", 'w', encoding='utf-8'), ensure_ascii=False)
print("BCOUNT", dict(kit.buildings)); print("CCOUNT", dict(kit.covers))
if nb < 4 * BASE_BUILDINGS or nc < 4 * BASE_COVERS:
    print('建物か遮蔽物が4倍に届かない'); sys.exit(1)
mb.export(ROOT, 'nether', 'oa:br_nether', 'ネザー会場', cv, kit, PLACES, HEAD, Y0, TOP, SEED, f"{ROOT}/data/oa/function/maps/nether/tiles", 'oa:maps/nether/tiles',
          supply_skip=('見張りの塔',), png=PNG, t0=T0, check_kw=dict(spawns_min=16, border_continuous=True, start=(12, 40)))
