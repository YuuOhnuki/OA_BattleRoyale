#!/usr/bin/env python3
"""OA Battle Royale 1.9.306: 天空島マップ「Cloud Frontier（雲の開拓地）」（oa:br_sky）。
使い方: py -3 scripts/build_map_sky.py <repo root> [--png 真上.png] [--seed N]

空に浮かぶ島々と飛行船の開拓地。中央の城はなく、大小の島を橋でつなぐ。島の形と配置は固定（作り直しても同じ）。
- 大きな島：空中港（中央）・浮遊都市・空の神殿・雲の農園・風車の高原・大型飛行船
- 中くらいの島：灯台・鍛冶場・庭園・気球の発着場・遺跡・雪の島・砂の島・見張りの岩
- 小さな島：見張り小屋・物置・祠・小さな飛行船など
- 橋はそれぞれの島の外周の接続地点どうしを結ぶ（中心どうしは結ばない）。大きな島・中くらいの島は2本以上の道を持つ。
y は会場の原点（絶対 80）からの相対。島の上面はおおむね -4〜+10。
試合後の作り直し（プラグインの MapRerollService）でも同じ会場に戻る。以前の島の抽選（maps/sky/roll）は互換のため何もしない関数として残す。
橋の崩落（プラグインの MapDisasters）は、post が書く oa:maps sky_bridges（橋の両端の座標と高さ）を読む。
"""
import sys, os, math, json, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mapkit as mk
import citykit as ck
import mapbase as mb
from mapkit import Canvas, HALF, N, OFF, passable, PLAY_HALF
from citykit import Kit, Frame, Pal, building, M
from mapbase import X, Z, smooth, level_site

T0 = time.time()
ROOT = sys.argv[1]
def arg(name, d=None): return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else d
SEED = int(arg('--seed', 20261208)); PNG = arg('--png')
HEAD = '# 生成: scripts/build_map_sky.py（直接編集しない）'
rng = np.random.default_rng(SEED)
Y0, TOP = -36, 36
cv = Canvas(Y0, TOP)
kit = Kit(cv, rng, 'sky')
PLACES = []
def place(x, z, name, size='small'):
    PLACES.append((x, z, name)); kit.poi(x, z, name, size)

# ====================================================================== 島
LAND = np.zeros((N, N), bool); H = np.full((N, N), Y0, int); B = np.full((N, N), Y0, int)
ISLES = []   # dict(name, c, r, top, size, mask, biome)
nA = smooth(12, SEED + 1)
def isle(name, cx, cz, r, top, size, biome='grass', lobes=None):
    th = np.arctan2(Z - cz, X - cx); dd = np.hypot(X - cx, Z - cz)
    k = int(abs(cx * 7 + cz * 3)) % 5
    rr = r * (1 + 0.10 * np.sin(3 * th + k) + 0.06 * np.sin(5 * th + 2 * k) + 0.05 * (nA * 2 - 1))
    m = dd < rr
    if lobes:
        for (lx, lz, lr) in lobes:
            m |= np.hypot(X - lx, Z - lz) < lr * (1 + 0.08 * (nA * 2 - 1))
            rr = np.where(np.hypot(X - lx, Z - lz) < lr, np.maximum(rr, lr + dd * 0), rr)
    m &= (np.abs(X) <= PLAY_HALF - 10) & (np.abs(Z) <= PLAY_HALF - 10)
    d = np.clip(dd / np.maximum(rr, 1), 0, 1)
    t = np.full(X.shape, top)
    depth = np.minimum(5 + (r * 0.42) * (1 - d) ** 0.8 + 4 * nA, top - Y0 - 4).astype(int)
    # 1.9.308：大きな島・中くらいの島は外側に1〜2段の段丘（歩いて上れる1段ずつ。中央は平ら）
    if size != 'small':
        k2 = smooth(9, SEED + 7 + len(ISLES))
        t = t + ((d > 0.55) & (k2 > 0.60)).astype(int) + ((d > 0.7) & (k2 > 0.74)).astype(int)
    LAND[m] = True; H[m] = t[m]; B[m] = (t - depth)[m]
    I = dict(name=name, c=(cx, cz), r=r, top=top, size=size, biome=biome, mask=m)
    ISLES.append(I)
    return I

# 1.9.308：島の面積を約2.5倍（半径1.58倍）にし、島と島の間を狭くした（大きな島どうし・まわりの島との隙間はおよそ15〜35）
L_PORT = isle('空中港', 0, 0, 56, 2, 'large', 'stone')
L_CITY = isle('浮遊都市', -100, -100, 58, 6, 'large', 'grass')
L_TEMP = isle('空の神殿', 102, -100, 52, 10, 'large', 'quartz')
L_FARM = isle('雲の農園', -100, 102, 56, 0, 'large', 'grass')
L_MILL = isle('風車の高原', 102, 102, 54, 4, 'large', 'grass')
M_RUIN = isle('遺跡の島', 0, -106, 24, 6, 'medium', 'stone')
M_SAND = isle('砂の島', 106, 0, 24, 0, 'medium', 'sand')
M_SNOW = isle('雪の島', 0, 106, 24, 8, 'medium', 'snow')
M_ROCK = isle('見張りの岩', -106, 0, 21, 10, 'medium', 'stone')
M_BALL = isle('気球の発着場', 0, -166, 22, 8, 'medium', 'grass')
M_SMITH = isle('鍛冶場の島', 166, 0, 22, 6, 'medium', 'stone')
M_GARD = isle('庭園の島', 0, 166, 22, 2, 'medium', 'grass')
M_LIGHT = isle('灯台の島', -166, 0, 22, 3, 'medium', 'stone')
# 小さな島（隙間に。半径11〜14、近くの島との隙間6〜20）
SMALL_NAMES = ['見張り小屋', '物置の島', '祠の島', '小さな飛行船', '花の島', '井戸の島', '古い塔', '鐘の島', '休憩所', '岩の小島', '風見の島', '補給所', '釣り場', '苔の島', '星見台', '旗の島', '木の島', '灯の小島']
AIRSHIP_SPOTS = [(-78, -176, 27), (166, -168, 13), (-168, 168, 14)]   # 飛行船を置く場所（小さな島を置かない）
sm = 0
for t in range(20000):
    if sm >= len(SMALL_NAMES): break
    x, z = int(rng.integers(-178, 179)), int(rng.integers(-178, 179)); r = int(rng.integers(11, 15))
    if max(abs(x), abs(z)) + r > PLAY_HALF - 12: continue
    gaps = [math.hypot(x - I['c'][0], z - I['c'][1]) - I['r'] * 1.12 - r * 1.12 for I in ISLES]
    if min(gaps) < 6 or min(gaps) > 20: continue
    if any(math.hypot(x - a, z - b) < r + R + 8 for a, b, R in AIRSHIP_SPOTS): continue
    if SMALL_NAMES[sm] == '小さな飛行船':
        sm += 1; continue
    isle(SMALL_NAMES[sm], x, z, r, int(rng.integers(-4, 9)), 'small', ['grass', 'stone', 'grass', 'snow', 'grass'][sm % 5]); sm += 1
print('isles', len(ISLES))

# ====================================================================== ボクセル（島の本体）
TOPB = {'grass': ('minecraft:grass_block', 'minecraft:grass_block', 'minecraft:moss_block'), 'stone': ('minecraft:stone', 'minecraft:andesite', 'minecraft:grass_block'),
        'quartz': ('minecraft:calcite', 'minecraft:grass_block', 'minecraft:smooth_quartz'), 'snow': ('minecraft:snow_block', 'minecraft:snow_block', 'minecraft:packed_ice'),
        'sand': ('minecraft:sand', 'minecraft:sand', 'minecraft:sandstone')}
SUB = {'grass': 'minecraft:dirt', 'stone': 'minecraft:stone', 'quartz': 'minecraft:calcite', 'snow': 'minecraft:dirt', 'sand': 'minecraft:sandstone'}
rn = rng.random((N, N))
BIOME = np.full((N, N), '', object)
for I in ISLES: BIOME[I['mask']] = I['biome']
for (xi, zi) in zip(*np.nonzero(LAND)):
    b = BIOME[xi, zi]; h, bt = int(H[xi, zi]), int(B[xi, zi])
    cv.g[xi, zi, bt - Y0:h - 3 - Y0] = cv.P('minecraft:stone' if rn[xi, zi] < 0.8 else 'minecraft:andesite')
    cv.g[xi, zi, max(bt, h - 3) - Y0:h - Y0] = cv.P(SUB[b])
    tb = TOPB[b]; cv.g[xi, zi, h - Y0] = cv.P(tb[int(rn[xi, zi] * 3) % 3] if rn[xi, zi] < 0.9 else tb[0])
    if rn[xi, zi] < 0.10:   # 1.9.308：島の裏のつらら（長さ1〜4）
        L_ = 1 + int(rn[xi, zi] * 40) % 4
        for k in range(1, L_ + 1):
            if bt - k >= Y0 + 1: cv.g[xi, zi, bt - k - Y0] = cv.P('minecraft:stone' if k < L_ else ('minecraft:andesite' if rn[xi, zi] < 0.05 else 'minecraft:dripstone_block'))

class SkyG:
    def __init__(self): self.cv = cv; self.H = H
    def h(self, x, z):
        x = max(-HALF, min(HALF, int(x))); z = max(-HALF, min(HALF, int(z)))
        return int(self.H[x + OFF, z + OFF])
G = SkyG()
from scipy import ndimage as ndi
EDGE = ndi.distance_transform_edt(LAND)   # 島の縁からの距離
kit.claimed[~LAND] = True

def flat_ok(x1, z1, x2, z2, edge=3):
    x1, x2 = sorted((x1, x2)); z1, z2 = sorted((z1, z2))
    if not (-HALF <= x1 and x2 <= HALF and -HALF <= z1 and z2 <= HALF): return False
    sl = (slice(x1 + OFF, x2 + OFF + 1), slice(z1 + OFF, z2 + OFF + 1))
    if not LAND[sl].all() or EDGE[sl].min() < edge: return False
    return int(H[sl].max() - H[sl].min()) <= 2

# ====================================================================== 材料
def P(**k): return Pal(**k)
P_HOUSE = [P(found='minecraft:cobblestone', floor='minecraft:oak_planks', wall='minecraft:white_terracotta', pillar='minecraft:stripped_oak_log', band='minecraft:stripped_oak_log',
             roof='minecraft:blue_terracotta' and 'minecraft:dark_oak_stairs', roof_full='minecraft:dark_oak_planks', roof_slab='minecraft:dark_oak_slab', door='oak', rail='minecraft:oak_fence'),
           P(found='minecraft:stone_bricks', floor='minecraft:spruce_planks', wall='minecraft:smooth_sandstone', pillar='minecraft:stripped_spruce_log', band='minecraft:stripped_spruce_log',
             roof='minecraft:brick_stairs', roof_full='minecraft:bricks', roof_slab='minecraft:brick_slab', door='spruce', rail='minecraft:spruce_fence'),
           P(found='minecraft:cobblestone', floor='minecraft:birch_planks', wall='minecraft:light_blue_terracotta', pillar='minecraft:stripped_birch_log', band='minecraft:stripped_birch_log',
             roof='minecraft:deepslate_tile_stairs', roof_full='minecraft:deepslate_tiles', roof_slab='minecraft:deepslate_tile_slab', door='birch', rail='minecraft:birch_fence'),
           P(found='minecraft:stone_bricks', floor='minecraft:cherry_planks', wall='minecraft:white_concrete', pillar='minecraft:stripped_cherry_log', band='minecraft:stripped_cherry_log',
             roof='minecraft:cherry_stairs', roof_full='minecraft:cherry_planks', roof_slab='minecraft:cherry_slab', door='cherry', rail='minecraft:cherry_fence'),
           P(found='minecraft:cobblestone', floor='minecraft:dark_oak_planks', wall='minecraft:stone_bricks', pillar='minecraft:stripped_dark_oak_log', band='minecraft:stripped_dark_oak_log',
             roof='minecraft:spruce_stairs', roof_full='minecraft:spruce_planks', roof_slab='minecraft:spruce_slab', door='dark_oak', rail='minecraft:dark_oak_fence'),
           P(found='minecraft:stone_bricks', floor='minecraft:oak_planks', wall='minecraft:yellow_terracotta', pillar='minecraft:stripped_oak_log', band='minecraft:stripped_oak_log',
             roof='minecraft:mangrove_stairs', roof_full='minecraft:mangrove_planks', roof_slab='minecraft:mangrove_slab', door='mangrove', rail='minecraft:mangrove_fence')]
P_TEMPLE = P(found='minecraft:quartz_bricks', floor='minecraft:smooth_quartz', wall='minecraft:quartz_bricks', pillar='minecraft:quartz_pillar', band='minecraft:chiseled_quartz_block',
             roof='minecraft:quartz_stairs', roof_full='minecraft:quartz_block', roof_slab='minecraft:quartz_slab', door='birch', glass='minecraft:light_blue_stained_glass_pane',
             light='minecraft:sea_lantern', stair='minecraft:quartz_stairs', flat='minecraft:smooth_quartz', rail='minecraft:birch_fence')
P_PORT = P(found='minecraft:stone_bricks', floor='minecraft:polished_andesite', wall='minecraft:white_concrete', pillar='minecraft:light_gray_concrete', band='minecraft:cyan_terracotta',
           roof='minecraft:waxed_cut_copper_stairs', roof_full='minecraft:waxed_copper_block', roof_slab='minecraft:waxed_cut_copper_slab', door='iron', glass='minecraft:light_blue_stained_glass_pane',
           light='minecraft:sea_lantern', stair='minecraft:polished_andesite_stairs', flat='minecraft:polished_andesite', rail='minecraft:iron_bars')
P_STONE = P(found='minecraft:cobblestone', floor='minecraft:spruce_planks', wall='minecraft:stone_bricks', pillar='minecraft:polished_andesite', band='minecraft:chiseled_stone_bricks',
            roof='minecraft:stone_brick_stairs', roof_full='minecraft:stone_bricks', roof_slab='minecraft:stone_brick_slab', door='spruce', stair='minecraft:spruce_stairs', rail='minecraft:spruce_fence')

def site_y(x1, z1, x2, z2):
    hs = sorted(G.h(x, z) for x in range(x1, x2 + 1) for z in range(z1, z2 + 1))
    return hs[len(hs) // 2]
def dims(w, d, r): return (w, d) if r % 2 == 0 else (d, w)
def place_building(x0, z0, w, d, r, Pl, y=None, **kw):
    W, D = dims(w, d, r)
    if not flat_ok(x0 - 2, z0 - 2, x0 + W + 1, z0 + D + 1, kw.pop('edge_isle', 2)): return None
    if not kit.free(x0 - 1, z0 - 1, x0 + W, z0 + D, kw.get('margin', 1), kw.get('edge', 8)): return None
    yy = site_y(x0, z0, x0 + W - 1, z0 + D - 1) if y is None else y
    level_site(kit, G, x0 - 2, z0 - 2, x0 + W + 1, z0 + D + 1, yy, 'minecraft:dirt', cv.get(x0 + W // 2, G.h(x0 + W // 2, z0 + D // 2), z0 + D // 2) if False else 'minecraft:grass_block', 0)
    kw.setdefault('found_depth', 3)
    return building(kit, x0, z0, w, d, r, yy, Pl, **kw)
def try_build(I, w, d, Pl, rad=None, tries=80, **kw):
    cx, cz = I['c']; rad = rad if rad is not None else I['r'] - 6
    for t in range(tries):
        a = rng.random() * 2 * math.pi; rr = rad * math.sqrt(rng.random())
        x, z = int(cx + rr * math.cos(a)), int(cz + rr * math.sin(a))
        f = place_building(x - w // 2, z - d // 2, w, d, int(rng.integers(0, 4)), Pl, **dict(kw))
        if f: return f
    return None
CHEST_BUDGET = [160]
def nch(k=1):
    c = max(0, min(k, CHEST_BUDGET[0])); CHEST_BUDGET[0] -= c; return c

# ====================================================================== 大型飛行船（島の一つとして扱う：甲板が足場）
SHIPS = []
def airship(name, cx, cz, L, W, yd, axis='x', size='large', hull='minecraft:spruce_planks', trim='minecraft:dark_oak_planks', sail='minecraft:white_wool'):
    """飛行船：船体（下へ細くなる）・甲板・低い舷側（1段のブロック）・船室・帆柱・上の気嚢（鎖で吊る、甲板から9マス上）。"""
    hl, hw = L // 2, W // 2
    deck = np.zeros((N, N), bool)
    cells = []
    for a in range(-hl, hl + 1):
        tip = max(0, abs(a) - (hl - hw))   # 船首・船尾を細く
        ww = hw - tip
        if ww < 1: continue
        for b in range(-ww, ww + 1):
            x, z = (cx + a, cz + b) if axis == 'x' else (cx + b, cz + a)
            cells.append((x, z, a, b, ww))
            deck[x + OFF, z + OFF] = True
    for (x, z, a, b, ww) in cells:
        cv.put(x, yd, z, 'minecraft:spruce_planks' if (a + 100) % 4 else 'minecraft:stripped_spruce_wood')
        depth = 1 + max(0, 3 - int(abs(b) * 3 / max(1, ww)))
        for k in range(1, depth + 1): cv.put(x, yd - k, z, hull if k < depth else trim)
        H[x + OFF, z + OFF] = yd; LAND[x + OFF, z + OFF] = True
        if abs(b) == ww: kit.put(x, yd + 1, z, trim, lock=False)   # 舷側（低い壁。橋の着地点で外せるよう固定しない）
    I = dict(name=name, c=(cx, cz), r=hl, top=yd, size=size, biome='ship', mask=deck)
    ISLES.append(I); SHIPS.append(I)
    kit.claimed[deck] = False
    # 帆柱（2本）と帆
    for a in (-hl // 2, hl // 2):
        x, z = (cx + a, cz) if axis == 'x' else (cx, cz + a)
        kit.col(x, z, yd + 1, yd + 8, 'minecraft:stripped_spruce_log[axis=y]')
        for b in range(-2, 3):
            for hgt in range(3, 7):
                xx, zz = (x + 1, z + b) if axis == 'x' else (x + b, z + 1)
                if b != 0 or True: kit.put(xx, yd + hgt, zz, sail) if abs(b) <= 2 - (hgt == 6) else None
        kit.claimed[x - 1 + OFF:x + 2 + OFF, z - 1 + OFF:z + 2 + OFF] = True
        kit.post(x, yd + 1, z)
    # 気嚢（楕円体、甲板の上 9〜15）と、四隅の鎖
    for a in range(-hl + 2, hl - 1):
        for b in range(-hw - 1, hw + 2):
            for hgt in range(9, 16):
                e = (a / (hl - 1)) ** 2 + (b / (hw + 1.2)) ** 2 + ((hgt - 12) / 3.4) ** 2
                if e <= 1 and e > 0.55:
                    x, z = (cx + a, cz + b) if axis == 'x' else (cx + b, cz + a)
                    kit.put(x, yd + hgt, z, ['minecraft:red_wool', 'minecraft:white_wool'][(a // 4) % 2])
    for (a, b) in ((-hl // 2 - 2, -hw + 1), (-hl // 2 - 2, hw - 1), (hl // 2 + 2, -hw + 1), (hl // 2 + 2, hw - 1)):
        x, z = (cx + a, cz + b) if axis == 'x' else (cx + b, cz + a)
        for hgt in range(1, 10):
            if cv.get(x, yd + hgt, z) == 'minecraft:air': kit.put(x, yd + hgt, z, 'minecraft:iron_chain[axis=y]')
        kit.claimed[x + OFF, z + OFF] = True
    return I

S_BIG = airship('大型飛行船', -78, -176, 54, 9, 8, 'x', 'large')
S_SMALL = airship('小さな飛行船', 166, -168, 26, 5, 4, 'x', 'small', sail='minecraft:light_blue_wool')
S_SMALL2 = airship('交易の飛行船', -168, 168, 28, 5, 2, 'z', 'small', hull='minecraft:oak_planks', sail='minecraft:yellow_wool')
EDGE = ndi.distance_transform_edt(LAND)

# 船室（大型飛行船の甲板の中央：building は甲板の上に建つ）
f = building(kit, S_BIG['c'][0] - 6, S_BIG['c'][1] - 3, 12, 7, 0, S_BIG['top'], P_HOUSE[4], floors=1, fh=4, roof='flat', name='船室', kind='ship_cabin', interior='house', chests=nch(2), rich=True, found_depth=0)
for I in (S_SMALL, S_SMALL2):
    cx, cz = I['c']
    building(kit, cx - 2, cz - 3, 5, 7, 1, I['top'], P_HOUSE[1], floors=1, fh=4, roof='flat', name='操舵室', kind='ship_cabin', interior='none', chests=nch(1), found_depth=0)

# ====================================================================== 橋（外周の接続地点どうし。大きな島・中くらいの島は2本以上）
def topf(x, z):
    return int(H[x + OFF, z + OFF]) if cv.inb(x, z) and LAND[x + OFF, z + OFF] else None
def gap(I, J): return math.hypot(I['c'][0] - J['c'][0], I['c'][1] - J['c'][1]) - I['r'] - J['r']
edges = sorted(((gap(ISLES[i], ISLES[j]), i, j) for i in range(len(ISLES)) for j in range(i + 1, len(ISLES))), key=lambda e: e[0])
parent = list(range(len(ISLES)))
def find(a):
    while parent[a] != a: parent[a] = parent[parent[a]]; a = parent[a]
    return a
deg = [0] * len(ISLES); built = set()
SHIPBUSY = kit.claimed.copy()
for I in SHIPS: SHIPBUSY |= ndi.binary_dilation(SHIPBUSY & I['mask'], iterations=2) & I['mask']
def bridge_plan_ok(mA, mB, I, J, w):
    return ck.bridge_plan(mA, mB, I['c'], J['c'], topf, kit, w, 0.34, (0, 3, -3, 6, -6, 9, -9, 12, -12)) is not None
kit.claimed[~LAND] = False
STYLES = ['wood', 'stone', 'rope', 'copper', 'deep', 'iron']
def try_bridge(i, j):
    I, J = ISLES[i], ISLES[j]
    st = STYLES[(i * 3 + j) % len(STYLES)]
    if 'ship' in (I['biome'], J['biome']): st = 'rope'
    w = 5 if I['size'] == 'large' and J['size'] == 'large' and 'ship' not in (I['biome'], J['biome']) else 3   # 1.9.308：飛行船の甲板は狭いので3
    mA = I['mask'] & ~SHIPBUSY if I['biome'] == 'ship' else I['mask']; mB = J['mask'] & ~SHIPBUSY if J['biome'] == 'ship' else J['mask']
    if bridge_plan_ok(mA, mB, I, J, w) is False: return False
    r_ = ck.bridge_between(kit, mA, mB, I['c'], J['c'], topf, w, st, max_slope=0.34)
    if r_ and not r_.get('bad'):
        deg[i] += 1; deg[j] += 1; built.add((i, j)); return True
    return False
# 1) 最小全域木（短い順。架けられなければ次へ）
for (gp, i, j) in edges:
    if gp > 60: break
    if find(i) != find(j) and try_bridge(i, j): parent[find(i)] = find(j)
# 2) 大きな島・中くらいの島は2本以上、小さな島も短い2本目があれば
for want, sizes in ((2, ('large', 'medium')), (2, ('small',))):
    for i, I in enumerate(ISLES):
        if I['size'] not in sizes: continue
        for (gp, a, b) in edges:
            if deg[i] >= want: break
            if gp > (55 if sizes[0] == 'large' else 30): break
            if i not in (a, b) or (a, b) in built: continue
            try_bridge(a, b)
kit.claimed[~LAND] = True
# つながらなかった小さな島は消す（大きな島・中くらいの島がつながらなければ失敗）
main_ = find(0); drop = []
for i, I in enumerate(ISLES):
    if find(i) != main_:
        if I['size'] != 'small': print('つながらない島', I['name']); sys.exit(1)
        for (xi, zi) in zip(*np.nonzero(I['mask'])): cv.g[xi, zi, :] = 0
        LAND[I['mask']] = False; BIOME[I['mask']] = ''; drop.append(i)
ISLES = [I for i, I in enumerate(ISLES) if i not in drop]; deg = [d_ for i, d_ in enumerate(deg) if i not in drop]
parent = list(range(len(ISLES)))
EDGE = ndi.distance_transform_edt(LAND)
print('dropped isles', len(drop))
roots = {0}
print('bridges', len(built), 'groups', len(roots), 'deg<2', [ISLES[i]['name'] for i in range(len(ISLES)) if deg[i] < 2 and ISLES[i]['size'] != 'small'])
if len(roots) > 1: kit.errors.append('islands_disconnected') if hasattr(kit, 'errors') else None

# ====================================================================== 島ごとの中身
# 1.9.308：池（草の島。深さ2、まわりに砂と草花）と畑（雲の農園・風車の高原。小麦の列と水路）。建物より先に場所を取る
def pond(I, rad):
    cx, cz = I['c']
    for t in range(120):
        a = rng.random() * 2 * math.pi; rr = (I['r'] - rad - 8) * math.sqrt(rng.random())
        x, z = int(cx + rr * math.cos(a)), int(cz + rr * math.sin(a))
        if not flat_ok(x - rad - 2, z - rad - 2, x + rad + 2, z + rad + 2, 4) or kit.claimed[x - rad - 2 + OFF:x + rad + 3 + OFF, z - rad - 2 + OFF:z + rad + 3 + OFF].any(): continue
        y = site_y(x - rad, z - rad, x + rad, z + rad)
        for dx in range(-rad - 2, rad + 3):
            for dz in range(-rad - 2, rad + 3):
                d = math.hypot(dx, dz)
                if d > rad + 1.6: continue
                X_, Z_ = x + dx, z + dz
                kit.col(X_, Z_, y + 1, y + 6, 'minecraft:air', lock=False)
                if d <= rad:
                    kit.put(X_, y - 2, Z_, 'minecraft:clay' if d > rad - 1 else 'minecraft:sand')
                    kit.put(X_, y - 1, Z_, 'minecraft:water'); kit.put(X_, y, Z_, 'minecraft:water')
                    if rng.random() < 0.06 and d < rad - 1: kit.put(X_, y + 1, Z_, 'minecraft:lily_pad')
                else:
                    kit.put(X_, y, Z_, 'minecraft:sand' if rng.random() < 0.6 else 'minecraft:grass_block')
                H[X_ + OFF, Z_ + OFF] = y
        kit.claimed[x - rad - 1 + OFF:x + rad + 2 + OFF, z - rad - 1 + OFF:z + rad + 2 + OFF] = True
        kit.covers['pond'] += 1
        return True
    return False
def field(I, w=11, d=9):
    cx, cz = I['c']
    for t in range(120):
        a = rng.random() * 2 * math.pi; rr = (I['r'] - 14) * math.sqrt(rng.random())
        x0, z0 = int(cx + rr * math.cos(a)) - w // 2, int(cz + rr * math.sin(a)) - d // 2
        if not flat_ok(x0 - 1, z0 - 1, x0 + w, z0 + d, 3) or kit.claimed[x0 - 1 + OFF:x0 + w + 1 + OFF, z0 - 1 + OFF:z0 + d + 1 + OFF].any(): continue
        y = site_y(x0, z0, x0 + w - 1, z0 + d - 1)
        level_site(kit, G, x0 - 1, z0 - 1, x0 + w, z0 + d, y, 'minecraft:dirt', 'minecraft:grass_block', 0)
        crop = ['minecraft:wheat[age=7]', 'minecraft:carrots[age=7]', 'minecraft:potatoes[age=7]', 'minecraft:beetroots[age=3]'][int(rng.integers(0, 4))]
        for dx in range(w):
            for dz in range(d):
                X_, Z_ = x0 + dx, z0 + dz
                if dz == d // 2: kit.put(X_, y, Z_, 'minecraft:water')   # 水路
                else:
                    kit.put(X_, y, Z_, 'minecraft:farmland[moisture=7]'); kit.put(X_, y + 1, Z_, crop, lock=False)
        for dx in range(-1, w + 1):   # まわりは低い垣根ではなく、草の通り道（柵で囲まない）
            for dz in (-1, d):
                kit.put(x0 + dx, y, z0 + dz, 'minecraft:coarse_dirt')
        kit.claimed[x0 - 1 + OFF:x0 + w + 1 + OFF, z0 - 1 + OFF:z0 + d + 1 + OFF] = True
        kit.covers['field'] += 1
        return True
    return False
for I in ISLES:
    if I['biome'] == 'grass' and I['size'] == 'large': pond(I, 5)
    elif I['biome'] == 'grass' and I['size'] == 'medium': pond(I, 3)
for _ in range(4): field(L_FARM)
for _ in range(2): field(L_MILL)
# 空中港：発着場の建物・管制塔・倉庫・桟橋
place(0, 0, '空中港', 'large')
# 1.9.308：空中港の中心に広場（「OA」のロゴとビーコン）。建物はこの外へ
YC = site_y(-17, -12, 16, 11)
level_site(kit, G, -17, -12, 16, 11, YC, 'minecraft:stone', 'minecraft:polished_andesite', 2)
mb.oa_logo_floor(kit, 0, 0, YC, back='minecraft:gray_concrete', beacon=True)
kit.claimed[-18 + OFF:18 + OFF, -13 + OFF:13 + OFF] = True
try_build(L_PORT, 22, 13, P_PORT, rad=30, floors=2, fh=5, roof='flat', name='旅客ターミナル', kind='terminal', interior='shop', chests=nch(2), rich=True)
try_build(L_PORT, 9, 9, P_PORT, rad=26, floors=4, fh=4, roof='terrace', roof_access=True, name='管制塔', kind='control_tower', interior='office', chests=nch(2))
for i in range(5): try_build(L_PORT, 14, 10, P_STONE, rad=44, floors=1, fh=6, roof='gable', name='貨物倉庫', kind='cargo', interior='factory', chests=nch(1))
for i in range(4): try_build(L_PORT, 9, 7, P_HOUSE[i], rad=46, floors=1, fh=4, roof='hip', name='整備小屋', kind='hangar_hut', interior='factory', chests=nch(1))
try_build(L_PORT, 12, 9, P_PORT, rad=40, floors=2, fh=4, roof='flat', roof_access=True, name='待合所', kind='terminal_annex', interior='shop', chests=nch(1))
# 浮遊都市：家と店と広場
for i in range(24):
    w, d, fl, rf = [(10, 8, 2, 'gable'), (11, 9, 2, 'hip'), (9, 8, 1, 'gable'), (12, 10, 3, 'flat'), (10, 9, 2, 'gable'), (11, 8, 2, 'hip')][i % 6]
    try_build(L_CITY, w, d, P_HOUSE[i % len(P_HOUSE)], floors=fl, roof=rf, roof_access=(rf == 'flat' and fl == 3), name=['家', '店', '家', '宿屋', '家', 'パン屋'][i % 6], kind='sky_house',
              interior=['house', 'shop', 'house', 'office', 'house', 'shop'][i % 6], chests=nch(1))
place(L_CITY['c'][0], L_CITY['c'][1], '浮遊都市', 'large')
# 空の神殿：大きな神殿と柱の列
try_build(L_TEMP, 21, 15, P_TEMPLE, rad=6, floors=2, fh=6, roof='gable', name='空の神殿', kind='sky_temple', interior='hall', chests=nch(2), rich=True)
for i in range(5): try_build(L_TEMP, 9, 9, P_TEMPLE, floors=1, fh=5, roof='hip', name='神官の家', kind='priest_house', interior='house', chests=nch(1))
try_build(L_TEMP, 11, 11, P_TEMPLE, floors=1, fh=7, roof='flat', name='祈りの間', kind='prayer_hall', interior='hall', chests=nch(1))
# 柱の列（神殿のまわりの石英の柱。間を通れる）
for t in range(40):
    a = rng.random() * 2 * math.pi; rr = L_TEMP['r'] * (0.45 + 0.35 * rng.random())
    x, z = int(L_TEMP['c'][0] + rr * math.cos(a)), int(L_TEMP['c'][1] + rr * math.sin(a))
    if not LAND[x + OFF, z + OFF] or EDGE[x + OFF, z + OFF] < 4 or kit.claimed[x - 1 + OFF:x + 2 + OFF, z - 1 + OFF:z + 2 + OFF].any(): continue
    y = G.h(x, z); hgt = int(rng.integers(4, 8))
    kit.col(x, z, y + 1, y + hgt, 'minecraft:quartz_pillar[axis=y]'); kit.put(x, y + hgt + 1, z, 'minecraft:chiseled_quartz_block')
    kit.claimed[x + OFF, z + OFF] = True; kit.covers['pillar'] += 1
place(L_TEMP['c'][0], L_TEMP['c'][1], '空の神殿', 'large')
# 雲の農園：納屋・農家・畑・温室
for i in range(7): try_build(L_FARM, [15, 11, 10, 13, 11, 10, 12][i], [11, 9, 8, 9, 9, 8, 9][i], P_HOUSE[(i + 2) % 6], floors=1 + (i in (1, 4)), fh=[6, 4, 4, 5, 4, 4, 5][i], roof='gable', name=['納屋', '農家', '物置', '温室', '農家', '物置', 'サイロ小屋'][i], kind='farm',
                    interior=['hall', 'house', 'factory', 'hall', 'house', 'factory', 'hall'][i], chests=nch(1))
place(L_FARM['c'][0], L_FARM['c'][1], '雲の農園', 'large')
# 風車の高原：風車3基と家
def windmill(I):
    f = try_build(I, 9, 9, P_HOUSE[0], floors=3, fh=4, roof='hip', name='風車', kind='windmill', interior='house', chests=nch(1))
    if not f: return
    yb = 3 * 4 + 1
    hx, hy, hz = f.at(4, yb, 9)   # 正面の壁の外、屋根の高さ
    for k in range(-5, 6):   # 十字の羽（正面から1マス外）
        for (dx, dy) in ((k, 0), (0, k)):
            x2, y2, z2 = f.at(4 + dx, yb + dy, 9 + 0)
            if cv.get(x2, y2, z2) == 'minecraft:air': kit.put(x2, y2, z2, 'minecraft:white_wool' if abs(k) > 1 else 'minecraft:stripped_oak_log')
for i in range(4): windmill(L_MILL)
for i in range(7): try_build(L_MILL, 10, 8, P_HOUSE[(i + 3) % 6], floors=1 + i % 2, roof='gable', name='家', kind='sky_house', interior='house', chests=nch(1))
place(L_MILL['c'][0], L_MILL['c'][1], '風車の高原', 'large')
place(S_BIG['c'][0], S_BIG['c'][1], '大型飛行船', 'large')
# 中くらいの島
def light_house(I):
    f = try_build(I, 9, 9, P_STONE, rad=3, floors=4, fh=4, roof='terrace', roof_access=True, name='灯台', kind='lighthouse', interior='none', chests=nch(1))
    if f: kit.put(*f.at(4, 17, 4), 'minecraft:sea_lantern') if cv.get(*f.at(4, 17, 4)) == 'minecraft:air' else None
light_house(M_LIGHT); try_build(M_LIGHT, 8, 7, P_HOUSE[2], floors=1, roof='gable', name='灯台守の家', kind='keeper', interior='house', chests=nch(1))
try_build(M_SMITH, 12, 9, P_STONE, rad=3, floors=1, fh=5, roof='gable', name='鍛冶場', kind='smithy', interior='factory', chests=nch(2))
try_build(M_SMITH, 9, 7, P_HOUSE[0], floors=1, roof='gable', name='炭焼き小屋', kind='smithy_hut', interior='factory', chests=nch(1))
try_build(M_GARD, 10, 8, P_HOUSE[3], rad=4, floors=1, fh=5, roof='hip', name='庭園の東屋', kind='pavilion', interior='hall', chests=nch(1))
try_build(M_GARD, 8, 7, P_HOUSE[2], floors=1, roof='hip', name='庭師の家', kind='gardener', interior='house', chests=nch(1))
try_build(M_BALL, 10, 8, P_HOUSE[5], rad=4, floors=2, roof='flat', roof_access=True, name='気球の待合所', kind='balloon_station', interior='shop', chests=nch(1))
try_build(M_BALL, 8, 7, P_HOUSE[1], floors=1, roof='gable', name='整備小屋', kind='balloon_hut', interior='factory', chests=nch(1))
try_build(M_RUIN, 11, 9, P_STONE, rad=3, floors=1, fh=5, roof='flat', name='崩れた見張り所', kind='ruin_post', interior='hall', chests=nch(1))
try_build(M_RUIN, 8, 8, P_STONE, floors=2, fh=4, roof='flat', roof_access=True, name='古い塔', kind='ruin_tower', interior='none', chests=nch(1))
try_build(M_SNOW, 9, 8, P_HOUSE[4], rad=3, floors=1, roof='gable', name='雪の小屋', kind='snow_hut', interior='house', chests=nch(1))
try_build(M_SNOW, 8, 7, P_HOUSE[4], floors=1, roof='gable', name='薪小屋', kind='snow_hut2', interior='factory', chests=nch(1))
try_build(M_SAND, 9, 8, P_HOUSE[1], rad=3, floors=1, roof='flat', name='砂の家', kind='sand_house', interior='house', chests=nch(1))
try_build(M_SAND, 8, 8, P_HOUSE[1], floors=1, roof='flat', roof_access=True, name='市場の屋台小屋', kind='sand_shop', interior='shop', chests=nch(1))
try_build(M_ROCK, 9, 9, P_STONE, rad=2, floors=3, fh=4, roof='terrace', roof_access=True, name='見張り塔', kind='watchtower', interior='none', chests=nch(1))
try_build(M_ROCK, 8, 7, P_STONE, floors=1, roof='flat', name='番小屋', kind='guard_hut', interior='house', chests=nch(1))
for I in ISLES:
    if I['size'] == 'medium': place(I['c'][0], I['c'][1], I['name'], 'medium')
# 気球（気球の発着場の上：かごは乗れない高さに浮かぶ飾り）
bx, bz = M_BALL['c'][0] + 9, M_BALL['c'][1] - 2
for hgt in range(16, 25):
    for a in range(-4, 5):
        for b in range(-4, 5):
            e = (a / 4.2) ** 2 + (b / 4.2) ** 2 + ((hgt - 20) / 4.2) ** 2
            if 0.6 < e <= 1: kit.put(bx + a, M_BALL['top'] + hgt, bz + b, ['minecraft:orange_wool', 'minecraft:yellow_wool'][(a + 10) // 3 % 2])
# 小さな島：小屋・祠・井戸・旗など
for i, I in enumerate([I for I in ISLES if I['size'] == 'small' and I['biome'] != 'ship']):
    f = try_build(I, [7, 8, 7][i % 3], 7, [P_HOUSE[i % 6], P_STONE][i % 2], rad=2, tries=40, floors=1, fh=4, roof=['gable', 'flat', 'hip'][i % 3], name=I['name'], kind='islet_hut',
                  interior=['house', 'factory', 'hall'][i % 3], chests=nch(1), edge_isle=1)
    place(I['c'][0], I['c'][1], I['name'], 'small')
    for t in range(30):   # 1.9.308：小さな島にも木を1〜2本
        x, z = int(I['c'][0] + rng.integers(-I['r'] + 3, I['r'] - 2)), int(I['c'][1] + rng.integers(-I['r'] + 3, I['r'] - 2))
        if LAND[x + OFF, z + OFF] and EDGE[x + OFF, z + OFF] >= 3 and not kit.claimed[x - 2 + OFF:x + 3 + OFF, z - 2 + OFF:z + 3 + OFF].any():
            if I['biome'] in ('grass', 'snow'): mb.tree(kit, G, x, z, 'spruce' if I['biome'] == 'snow' else ['oak', 'birch', 'cherry'][int(rng.integers(0, 3))])
            break
for I in SHIPS[1:]: place(I['c'][0], I['c'][1], I['name'], 'small')

# ====================================================================== 道（1.9.308）
PATHB = {'grass': 'minecraft:dirt_path', 'stone': 'minecraft:polished_andesite', 'snow': 'minecraft:gravel', 'sand': 'minecraft:smooth_sandstone', 'quartz': 'minecraft:quartz_bricks'}
def path_line(ax, az, bx, bz):
    n = int(max(abs(bx - ax), abs(bz - az)))
    for k in range(n + 1):
        x = int(round(ax + (bx - ax) * k / max(1, n))); z = int(round(az + (bz - az) * k / max(1, n)))
        for dx, dz in ((0, 0), (1, 0), (0, 1)):
            X_, Z_ = x + dx, z + dz
            if not cv.inb(X_, Z_) or not LAND[X_ + OFF, Z_ + OFF] or kit.claimed[X_ + OFF, Z_ + OFF]: continue
            b = BIOME[X_ + OFF, Z_ + OFF]
            if b not in PATHB: continue
            y = G.h(X_, Z_); tb = cv.get(X_, y, Z_)
            if any(k_ in tb for k_ in ('grass_block', 'stone', 'andesite', 'snow_block', 'sand', 'calcite', 'moss_block', 'packed_ice', 'smooth_quartz')) and cv.get(X_, y + 1, Z_) in ('minecraft:air', 'minecraft:short_grass') :
                cv.put(X_, y, Z_, PATHB[b]); cv.put(X_, y + 1, Z_, 'minecraft:air')
npath = 0
for b_ in kit.bridges:
    if b_.get('bad'): continue
    for (ex, ez) in (b_['a'], b_['b']):
        I = next((I for I in ISLES if I['mask'][ex + OFF, ez + OFF] and I['biome'] != 'ship'), None)
        if I is None: continue
        path_line(ex, ez, I['c'][0], I['c'][1]); npath += 1
print('paths', npath)

# ====================================================================== 遮蔽物・木・花
def scatter(fn, n, area, tries=8000):
    c = 0; t = 0
    while c < n and t < tries:
        t += 1; x, z = int(rng.integers(-PLAY_HALF + 8, PLAY_HALF - 8)), int(rng.integers(-PLAY_HALF + 8, PLAY_HALF - 8))
        if not LAND[x + OFF, z + OFF] or EDGE[x + OFF, z + OFF] < 4 or not area(x, z): continue
        if fn(x, z): c += 1
    return c
ISL = lambda x, z: BIOME[x + OFF, z + OFF] != ''
scatter(lambda x, z: mb.boulder(kit, G, x, z, 1.3 + rng.random() * 1.2, ('stone', 'andesite', 'mossy_cobblestone', 'cobblestone'), 'rock', ore=((1 if rng.random() < .5 else 3), 2) if rng.random() < 0.35 else None), 380, ISL)
scatter(lambda x, z: mb.crates(kit, G, x, z, None, 'minecraft:barrel[facing=up,open=false]', 'crates'), 180, ISL)
scatter(lambda x, z: mb.low_wall(kit, G, x, z, int(rng.integers(3, 7)), ['x', 'z'][int(rng.integers(0, 2))], 'minecraft:stone_bricks', 'minecraft:stone_brick_slab', 'low_wall'), 110, ISL)
scatter(lambda x, z: mb.hay(kit, G, x, z), 40, lambda x, z: L_FARM['mask'][x + OFF, z + OFF] or L_MILL['mask'][x + OFF, z + OFF])
scatter(lambda x, z: mb.fallen_log(kit, G, x, z, int(rng.integers(4, 7)), ['x', 'z'][int(rng.integers(0, 2))], 'minecraft:oak_log'), 50, lambda x, z: BIOME[x + OFF, z + OFF] == 'grass')
for t in range(3600):   # 1.9.308：島が大きくなった分、木と草花を増やした（以前1400）
    x, z = int(rng.integers(-195, 196)), int(rng.integers(-195, 196))
    if not LAND[x + OFF, z + OFF] or EDGE[x + OFF, z + OFF] < 3: continue
    b = BIOME[x + OFF, z + OFF]
    if b == 'grass' and rng.random() < 0.3: mb.tree(kit, G, x, z, ['oak', 'birch', 'oak', 'cherry'][int(rng.integers(0, 4))] if rng.random() > 0.2 else 'oak')
    elif b == 'snow' and rng.random() < 0.3: mb.tree(kit, G, x, z, 'spruce')
    elif not kit.claimed[x + OFF, z + OFF]:
        y = G.h(x, z)
        if cv.get(x, y + 1, z) == 'minecraft:air' and 'grass_block' in cv.get(x, y, z):
            cv.put(x, y + 1, z, ['minecraft:short_grass', 'minecraft:dandelion', 'minecraft:poppy', 'minecraft:cornflower', 'minecraft:short_grass'][int(rng.integers(0, 5))])

# ====================================================================== チェスト・鉱石・開始地点
CHEST_SEP = [11]   # 1.9.307：野外のチェストどうしの間隔（『チェストが多い』地点のまわりでは半分）
def ground_chest(x, z):
    if not LAND[x + OFF, z + OFF] or EDGE[x + OFF, z + OFF] < 3: return False
    y = G.h(x, z)
    if kit.claimed[x - 1 + OFF:x + 2 + OFF, z - 1 + OFF:z + 2 + OFF].any(): return False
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
while len(cv.chests) + len(cv.riches) < 165 and t < 40000:
    t += 1; ground_chest(int(rng.integers(-188, 189)), int(rng.integers(-188, 189)))
mb.pick_riches(kit, kit.roles, 12)   # 1.9.307：9→12。チェストが多い地点の近くから優先
mb.ore_veins(kit, G, 160, lambda x, z: LAND[x + OFF, z + OFF], kit.roles, kinds=(1, 3))   # 1.9.307：鉱脈（かたまり）で、鉱石が多い地点に偏らせる
cands = [c for c in mb.spawn_candidates(kit, G, lambda x, z: LAND[x + OFF, z + OFF] and EDGE[x + OFF, z + OFF] >= 6, step=4, void_ok=True)
         if 'wool' not in cv.get(c[0], c[1] - 1, c[2])]
cands = [c for c in cands if mb.near_chest(cv, c, 40)]   # 1.9.307：近くにチェストがある候補から選ぶ（選んだあとで落とすと20か所に届かない）
sp = kit.pick_spawns(cands, n=20, min_sep=28, center_avoid=42)   # 1.9.307：32→28（チェストの近くの候補だけにしたため）
cv.spawns = [p for p in sp if mb.near_chest(cv, p, 40)]
print('spawn candidates', len(cands), 'chosen', len(cv.spawns))

# 1.9.308：到達の検査の起点は中心にいちばん近い開始地点（中心 (0,0) は旅客ターミナルの壁のことがある）
START = min(((p_[0], p_[2]) for p_ in cv.spawns), key=lambda q: q[0] ** 2 + q[1] ** 2) if cv.spawns else (0, 0)
# ====================================================================== 書き出し
def extra(n, r):
    x1, z1, x2, z2 = r
    box_ = f"dx={x2 - x1},dy={TOP - Y0},dz={z2 - z1}"
    return [f"execute positioned ~{x1} ~{Y0} ~{z1} run kill @e[type=minecraft:marker,tag=oa.gim,{box_}]",
            f"execute positioned ~{x1} ~{Y0} ~{z1} run kill @e[type=minecraft:block_display,tag=oa.mdeco,{box_}]",
            f"execute positioned ~{x1} ~{Y0} ~{z1} run kill @e[type=minecraft:block_display,tag=oa.isle,{box_}]"]
rep = mb.export(ROOT, 'sky', 'oa:br_sky', '天空島', cv, kit, PLACES, HEAD, Y0, TOP, SEED, f"{ROOT}/data/oa/function/maps/sky/tiles", 'oa:maps/sky/tiles',
                supply_skip=(), png=PNG, t0=T0, extra=extra, check_kw=dict(spawns_min=16, border_continuous=False, start=START, void_ok=True))
# 橋の両端（プラグインの橋の崩落が読む）を post に足す。以前の島の抽選の状態（sky_region）は消す
D = f"{ROOT}/data/oa/function/maps/sky"
post = open(f"{D}/post.mcfunction", encoding='utf-8').read().rstrip('\n').split('\n')
br_ = [b for b in kit.bridges if not b.get('bad')]
extra_post = ["data remove storage oa:maps sky_region", "data modify storage oa:maps sky_bridges set value []"]
for b in br_:
    extra_post.append(f"data modify storage oa:maps sky_bridges append value {{ax:{b['a'][0]},az:{b['a'][1]},bx:{b['b'][0]},bz:{b['b'][1]},y:{min(b['ya'], b['yb']) + 80},w:{b['width']}}}")
post = post[:-1] + extra_post + post[-1:]
open(f"{D}/post.mcfunction", 'w', encoding='utf-8').write('\n'.join(post) + '\n')
open(f"{D}/roll.mcfunction", 'w', encoding='utf-8').write(f"{HEAD}。1.9.306 から天空島は固定の配置になり、島の抽選はしない（map/internal/job/begin からの呼び出しの互換のため残す）\n")
open(f"{D}/layout.mcfunction", 'w', encoding='utf-8').write(f"{HEAD}。1.9.306 から使わない（互換のため残す。地点名は post が登録する）\n")
print('sky bridges', len(br_))
