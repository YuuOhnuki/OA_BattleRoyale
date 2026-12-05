#!/usr/bin/env python3
"""OA Battle Royale 1.9.306: 地上マップ「Green Valley（自然と都市の融合）」（oa:br）。
使い方: py -3 scripts/build_map_br.py <repo root> [--png 真上.png] [--seed N]

地域（中心 0,0、x=東、z=南）：
- 中央市街地（-70〜70, -60〜62）：碁盤の目の街路、高層オフィス・ショッピングモール（地下駐車場）・ホテル・飲食店・コンビニ・中央広場
- 鉄道と駅（z=-92 の東西の線路）：駅舎・ホーム・跨線橋、川を渡る鉄橋、東の山を抜けるトンネル
- ダムと貯水池（北東の山あい）：堤体の上を歩ける、管理塔の階段、放水路から川が始まる
- 川（北東から南西へ）：道路橋・鉄橋、川辺の公園と下水道の出口
- 工業地区（東、川の東岸）：倉庫・コンテナ置き場・工場と煙突・工事現場とクレーン
- 農村（西）：畑・納屋・風車・サイロ・温室・農家
- 住宅街と学校（南西）、東の住宅街（南東）：形・色・屋根の違う家、庭と柵、公園、給水塔、ガソリンスタンド
- 森林公園（北西）：林・キャンプ場・丸太小屋・展望台／採石場（北）／山の展望台（北東の峰）
中央に城や城壁は置かない。主要な建物はすべて中に入れる。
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
SEED = int(arg('--seed', 20261205)); PNG = arg('--png')
HEAD = '# 生成: scripts/build_map_br.py（直接編集しない）'
rng = np.random.default_rng(SEED)
Y0, TOP = -24, 60
WL = 0
cv = Canvas(Y0, TOP)
kit = Kit(cv, rng, 'br')
PLACES = []
def place(x, z, name, size='small'):
    PLACES.append((x, z, name)); kit.poi(x, z, name, size)

# ====================================================================== 地形
n1 = smooth(70, SEED + 1) * 2 - 1; n2 = smooth(24, SEED + 2) * 2 - 1; n3 = smooth(9, SEED + 3)
Hf = 4 + 2.4 * n1 + 1.1 * n2
MTN = blob(178, -175, 62, 40, 1.25) + blob(92, -182, 48, 26, 1.3) + blob(188, -108, 34, 16, 1.2) + blob(140, -196, 40, 20)
Hf += MTN * (0.85 + 0.3 * n3)
Hf += blob(-155, -155, 75, 11, 1.1) + blob(-185, -110, 30, 6)       # 北西の丘（森林公園）
Hf += blob(-40, 175, 50, 5) + blob(150, 170, 45, 6)                    # 南の丘
RES_C = (140, -172); RES_R = 25
res_d = np.hypot(X - RES_C[0], Z - RES_C[1])
Hf = np.where(res_d < RES_R + 10, Hf * np.clip((res_d - RES_R) / 10, 0, 1) + 14 * (1 - np.clip((res_d - RES_R) / 10, 0, 1)), Hf)
RESERVOIR = res_d < RES_R
Hf = np.where((res_d >= RES_R) & (res_d < RES_R + 9), np.maximum(Hf, 23), Hf)      # 縁は水面より高く（水があふれない）
Hf = np.where(RESERVOIR, 12, Hf)
# 平らにする所（街・駅・農村・住宅街・工業地区）
Hf = flatten(Hf, -74, -66, 74, 66, 4, 14)
Hf = flatten(Hf, -48, -108, 48, -66, 4, 10)
Hf = flatten(Hf, -192, -55, -105, 48, 4.5, 16)
Hf = flatten(Hf, -190, 52, -72, 145, 5, 14)
Hf = flatten(Hf, 104, 58, 190, 152, 5, 14)
Hf = flatten(Hf, 116, -72, 192, 34, 4, 12)
Hf = flatten(Hf, -200, -98, 140, -86, 4, 8)          # 線路の帯（東の山はトンネル）
# 川
RIVER = [(140, -140), (128, -112), (116, -86), (104, -55), (98, -8), (88, 42), (62, 78), (40, 104), (0, 128), (-36, 148), (-90, 164), (-130, 173), (-205, 186)]
rd = poly_dist(RIVER)
RW = 5.5 + 1.5 * (smooth(30, SEED + 9) * 2 - 1)
bank = np.clip((rd - RW) / 9, 0, 1)
Hf = np.where(rd < RW + 9, np.minimum(Hf, -3 * (1 - bank) + Hf * bank + 0 * bank), Hf)
WATER = (rd < RW)
Hf = np.where(WATER, -4 + 1.2 * (rd / RW), Hf)
# 放水路（ダムの下から川へ）
Hf = np.where((np.abs(X - 140) <= 3) & (Z > -146) & (Z < -136), np.minimum(Hf, -2), Hf)
WATER |= (np.abs(X - 140) <= 2) & (Z > -142) & (Z < -136)
H = np.round(Hf).astype(int)
H = np.clip(H, Y0 + 6, TOP - 14)
H[WATER] = np.minimum(H[WATER], -2)

# 地面の材料
rn = rng.random((N, N))
top = np.full((N, N), 'minecraft:grass_block', object); sub = np.full((N, N), 'minecraft:dirt', object)
mtn = MTN > 8
top[mtn & (H >= 14)] = np.where(rn[mtn & (H >= 14)] < 0.6, 'minecraft:stone', 'minecraft:andesite')
top[mtn & (H >= 34)] = 'minecraft:snow_block'
sub[mtn & (H >= 14)] = 'minecraft:stone'
shore = (rd < RW + 2.5) | (res_d < RES_R + 2)
top[shore & (H <= 2)] = np.where(rn[shore & (H <= 2)] < 0.7, 'minecraft:sand', 'minecraft:gravel')
top[WATER] = 'minecraft:gravel'; top[RESERVOIR] = 'minecraft:gravel'
forest = (np.hypot(X + 150, Z + 150) < 62)
top[forest & (rn < 0.25) & ~mtn] = 'minecraft:podzol'; top[forest & (rn > 0.95) & ~mtn] = 'minecraft:moss_block'
G = Ground(cv, H, top, sub)
for (x, z) in zip(*np.nonzero(WATER)):
    kit.col(int(x) - OFF, int(z) - OFF, int(H[x, z]) + 1, WL, 'minecraft:water', lock=False)
for (x, z) in zip(*np.nonzero(RESERVOIR)):
    kit.col(int(x) - OFF, int(z) - OFF, 13, 20, 'minecraft:water', lock=False)
WMASK = WATER | RESERVOIR
for (x, z) in zip(*np.nonzero(WMASK)): kit.claimed[x, z] = True    # 水の上には建てない（橋は別に作る）

# ====================================================================== 材料
P_OFFICE = [Pal(wall='minecraft:light_gray_concrete', pillar='minecraft:smooth_stone', band='minecraft:polished_andesite', floor='minecraft:smooth_stone', flat='minecraft:smooth_stone',
                glass='minecraft:light_blue_stained_glass_pane', door='iron', stair='minecraft:stone_brick_stairs', light='minecraft:sea_lantern', carpet='minecraft:gray_carpet'),
            Pal(wall='minecraft:white_concrete', pillar='minecraft:polished_deepslate', band='minecraft:polished_deepslate', floor='minecraft:polished_andesite', flat='minecraft:polished_andesite',
                glass='minecraft:gray_stained_glass_pane', door='iron', stair='minecraft:polished_andesite_stairs', light='minecraft:sea_lantern', carpet='minecraft:light_gray_carpet'),
            Pal(wall='minecraft:bricks', pillar='minecraft:stone_bricks', band='minecraft:stone_bricks', floor='minecraft:spruce_planks', flat='minecraft:stone_bricks',
                glass='minecraft:glass_pane', door='dark_oak', stair='minecraft:spruce_stairs', light='minecraft:lantern[hanging=true]', carpet='minecraft:green_carpet'),
            Pal(wall='minecraft:cyan_terracotta', pillar='minecraft:quartz_pillar', band='minecraft:quartz_block', floor='minecraft:birch_planks', flat='minecraft:quartz_block',
                glass='minecraft:light_blue_stained_glass_pane', door='birch', stair='minecraft:birch_stairs', light='minecraft:sea_lantern', carpet='minecraft:cyan_carpet')]
P_HOUSE = [
    Pal(wall='minecraft:white_terracotta', pillar='minecraft:stripped_dark_oak_log', band='minecraft:dark_oak_planks', roof='minecraft:dark_oak_stairs', roof_full='minecraft:dark_oak_planks', roof_slab='minecraft:dark_oak_slab', door='dark_oak', carpet='minecraft:red_carpet'),
    Pal(wall='minecraft:bricks', pillar='minecraft:stone_bricks', band='minecraft:spruce_planks', roof='minecraft:deepslate_tile_stairs', roof_full='minecraft:deepslate_tiles', roof_slab='minecraft:deepslate_tile_slab', door='spruce', floor='minecraft:spruce_planks', carpet='minecraft:blue_carpet'),
    Pal(wall='minecraft:birch_planks', pillar='minecraft:stripped_birch_log', band='minecraft:stripped_birch_log', roof='minecraft:spruce_stairs', roof_full='minecraft:spruce_planks', roof_slab='minecraft:spruce_slab', door='birch', floor='minecraft:oak_planks', carpet='minecraft:lime_carpet'),
    Pal(wall='minecraft:yellow_terracotta', pillar='minecraft:stripped_spruce_log', band='minecraft:spruce_planks', roof='minecraft:brick_stairs', roof_full='minecraft:bricks', roof_slab='minecraft:brick_slab', door='spruce', carpet='minecraft:orange_carpet'),
    Pal(wall='minecraft:light_blue_terracotta', pillar='minecraft:white_concrete', band='minecraft:white_concrete', roof='minecraft:cut_copper_stairs', roof_full='minecraft:cut_copper', roof_slab='minecraft:cut_copper_slab', door='oak', carpet='minecraft:white_carpet'),
    Pal(wall='minecraft:mud_bricks', pillar='minecraft:stripped_oak_log', band='minecraft:oak_planks', roof='minecraft:mangrove_stairs', roof_full='minecraft:mangrove_planks', roof_slab='minecraft:mangrove_slab', door='mangrove', carpet='minecraft:brown_carpet'),
    Pal(wall='minecraft:white_concrete', pillar='minecraft:gray_concrete', band='minecraft:gray_concrete', roof='minecraft:polished_blackstone_brick_stairs', roof_full='minecraft:polished_blackstone_bricks', roof_slab='minecraft:polished_blackstone_brick_slab', door='iron', flat='minecraft:gray_concrete', floor='minecraft:birch_planks', glass='minecraft:glass_pane', carpet='minecraft:gray_carpet'),
    Pal(wall='minecraft:pink_terracotta', pillar='minecraft:stripped_cherry_log', band='minecraft:cherry_planks', roof='minecraft:cherry_stairs', roof_full='minecraft:cherry_planks', roof_slab='minecraft:cherry_slab', door='cherry', floor='minecraft:cherry_planks', carpet='minecraft:pink_carpet'),
]

def site_y(x1, z1, x2, z2):
    hs = sorted(G.h(x, z) for x in range(x1, x2 + 1, 2) for z in range(z1, z2 + 1, 2))
    return hs[len(hs) // 2]

def dims(w, d, r): return (w, d) if r % 2 == 0 else (d, w)

def place_building(x0, z0, w, d, r, P, y=None, path_to=None, **kw):
    """敷地をならしてから建てる。path_to=(x,z) なら扉の前から道まで小道。"""
    W, D = dims(w, d, r)
    if not kit.free(x0 - 1, z0 - 1, x0 + W, z0 + D, kw.get('margin', 1), kw.get('edge', 8)): return None
    yy = site_y(x0, z0, x0 + W - 1, z0 + D - 1) if y is None else y
    level_site(kit, G, x0 - 2, z0 - 2, x0 + W + 1, z0 + D + 1, yy, margin=3)
    f = building(kit, x0, z0, w, d, r, yy, P, **kw)
    if f is None: return None
    for lx in range(w):
        for lz in range(d):
            xx, zz = f.xz(lx, lz); G.H[xx + OFF, zz + OFF] = yy
    if path_to is not None:
        fx, _, fz = f.at(w // 2, 0, d)
        path(fx, fz, *path_to)
    return f

def path(x1, z1, x2, z2, mat='minecraft:dirt_path'):
    for (x, z) in ck.line4((x1, z1), (x2, z2)):
        if not cv.inb(x, z) or kit.claimed[x + OFF, z + OFF] and not cv.get(x, G.h(x, z), z).startswith('minecraft:grass'):
            continue
        y = G.h(x, z)
        if 'grass' in cv.get(x, y, z) or 'dirt' in cv.get(x, y, z) or 'podzol' in cv.get(x, y, z):
            cv.put(x, y, z, mat)
            if not passable(cv.get(x, y + 1, z)) and not kit.locked(x, y + 1, z): cv.put(x, y + 1, z, 'minecraft:air')

def garden_fence(x1, z1, x2, z2, gate, mat='minecraft:oak_fence'):
    """敷地を柵で囲む（ゲート1つ）。"""
    pts = [(x1, z1), (x2, z1), (x2, z2), (x1, z2), (x1, z1)]
    def yf(x, z):
        if kit.locked(x, G.h(x, z) + 1, z) or not passable(cv.get(x, G.h(x, z) + 1, z)): return None
        return G.h(x, z) + 1
    kit.fence_line(pts, yf, mat, gate_at={gate})
    gx, gz = gate; kit.clear_need(gx, G.h(gx, gz) + 1, gz) if False else None

# ====================================================================== 道路網
ROADMASK = np.zeros((N, N), bool)
CITY_X = [-66, -22, 22, 66]; CITY_Z = [-60, 0, 62]
for x in CITY_X: road(kit, G, [(x, -60), (x, 62)], 5, 2, mark=ROADMASK)
for z in CITY_Z: road(kit, G, [(-66, z), (66, z)], 5, 2, mark=ROADMASK)
def span_road(pts, width=5, walk=1, lamps=18):
    """川を渡る所は橋（水を埋めない）。それ以外は普通の道。"""
    cen = []
    for (a, b) in zip(pts, pts[1:]):
        c = ck.line4(a, b); cen += c if not cen else c[1:]
    segs = []; cur = []; wet = None
    for c in cen:
        w_ = WATER[c[0] + OFF, c[1] + OFF] or any(WATER[c[0] + OFF + dx, c[1] + OFF + dz] for dx in (-3, 0, 3) for dz in (-3, 0, 3) if 0 <= c[0] + OFF + dx < N and 0 <= c[1] + OFF + dz < N)
        if wet is None or w_ == wet: cur.append(c)
        else: segs.append((wet, cur)); cur = [cur[-1], c]
        wet = w_
    segs.append((wet, cur))
    # 1.9.311：道を先に作り、橋の両端はその道の高さに合わせる（以前は橋のあとに道が自分の高さで端を上書きして段差になった）
    for wet, sg in segs:
        if len(sg) >= 2 and not wet:
            road(kit, G, [sg[0], sg[-1]] if len(sg) == 2 else sg[::max(1, len(sg) // 6)] + [sg[-1]], width, walk, lamps=lamps, mark=ROADMASK)
    for wet, sg in segs:
        if len(sg) >= 2 and wet:
            road_bridge(sg, width + 2 * walk)

BRIDGES_DONE = []
def road_bridge(sg, width):
    """道路橋：両岸の高さを結ぶ橋板（1.9.311：真ん中は水面+3、両端へ2マスに1段ずつ下りて岸の道の高さにつなぐ。段には階段）、石の欄干（塀の線）、橋脚。
    以前は両岸の高い方に合わせた平らな板で、低い岸の側に3段の段差が残って渡れなかった。"""
    n = len(sg)
    ya = G.h(*sg[0]); yb = G.h(*sg[-1]); top = max(ya, yb, WL + 3)
    hy = [max(min(top, ya + (i + 1) // 2, yb + (n - i) // 2), WL + 1 if WATER[sg[i][0] + OFF, sg[i][1] + OFF] else -99) for i in range(n)]
    hy[0] = ya; hy[-1] = yb
    for i in range(1, n - 1): hy[i] = max(hy[i], min(hy[i - 1], hy[i + 1]))
    hw = width // 2
    major_x = abs(sg[-1][0] - sg[0][0]) >= abs(sg[-1][1] - sg[0][1])
    sgn = (1 if sg[-1][0] > sg[0][0] else -1) if major_x else (1 if sg[-1][1] > sg[0][1] else -1)
    up_f = ('east' if sgn > 0 else 'west') if major_x else ('south' if sgn > 0 else 'north')
    dn_f = {'east': 'west', 'west': 'east', 'south': 'north', 'north': 'south'}[up_f]
    deck = {}
    for i, (x, z) in enumerate(sg):
        for o in range(-hw, hw + 1):
            c = (x, z + o) if major_x else (x + o, z)
            if c not in deck or hy[i] > hy[deck[c]]: deck[c] = i
    sgset = set(sg)
    for (x, z), i in deck.items():
        y = hy[i]
        stair = None
        if 0 < i < n - 1 and hy[i] > hy[i - 1] and hy[i] > hy[min(n - 1, i + 1)] - 1 and hy[i] - hy[i - 1] == 1: stair = up_f
        if 0 < i < n - 1 and hy[i] > hy[i + 1] and hy[i] - hy[i + 1] == 1 and hy[i - 1] >= hy[i]: stair = dn_f
        b = 'minecraft:stone_bricks' if (x, z) not in sgset else 'minecraft:gray_concrete'
        kit.put(x, y, z, b if not stair else f'minecraft:stone_brick_stairs[facing={stair},half=bottom,shape=straight,waterlogged=false]')
        if not WATER[x + OFF, z + OFF]:
            for yy in range(y - 1, y - 6, -1):
                if passable(cv.get(x, yy, z)) or 'water' in cv.get(x, yy, z): kit.put(x, yy, z, 'minecraft:stone_bricks')
                else: break
        kit.col(x, z, y + 1, y + 5, 'minecraft:air'); kit.claimed[x + OFF, z + OFF] = True; ROADMASK[x + OFF, z + OFF] = True
        G.H[x + OFF, z + OFF] = y
    for i, (x, z) in enumerate(sg):
        y = hy[i]
        for o in (-hw - 1, hw + 1):
            c = (x, z + o) if major_x else (x + o, z)
            if c in deck: continue
            kit.put(c[0], y, c[1], 'minecraft:stone_bricks'); kit.put(c[0], y + 1, c[1], 'minecraft:stone_brick_wall')
            kit.claimed[c[0] + OFF, c[1] + OFF] = True
            if i % 7 == 3:
                kit.col(c[0], c[1], G.h(c[0], c[1]) - 3 if WATER[c[0] + OFF, c[1] + OFF] else G.h(c[0], c[1]), y - 1, 'minecraft:stone_bricks')
        if i % 7 == 3:
            for o in range(-hw, hw + 1):
                c = (x, z + o) if major_x else (x + o, z)
                for yy in range(y - 1, -6, -1):
                    if cv.get(c[0], yy, c[1]) in ('minecraft:water', 'minecraft:air') or yy == y - 1: kit.put(c[0], yy, c[1], 'minecraft:stone_bricks' if yy < y - 1 else 'minecraft:stone_brick_slab[type=top]')
                    else: break
    for c in sg: kit.clear_need(c[0], hy[deck[c]] + 1, c[1])
    BRIDGES_DONE.append((sg[0], sg[-1], top))
    steps = max(abs(hy[i + 1] - hy[i]) for i in range(n - 1)) if n > 1 else 0
    kit.bridges.append(dict(a=sg[0], b=sg[-1], ya=ya, yb=yb, length=n, width=width, style='road', intrusion=0, bad=None if steps <= 1 else [('段差', steps)]))

span_road([(-66, 0), (-110, 2), (-150, 0), (-186, 0)])                 # 西：農村へ
span_road([(-66, 62), (-96, 78), (-130, 76), (-186, 76)])              # 南西：住宅街へ
span_road([(66, 0), (98, -2), (126, -6), (188, -6)])                   # 東：川を渡って工業地区へ
span_road([(66, 62), (88, 74), (112, 80), (186, 80)])                  # 南東：川を渡って東の住宅街へ
span_road([(-66, -60), (-72, -84), (-84, -118), (-110, -140)])          # 北西：森林公園へ（踏切）
span_road([(66, -60), (82, -84), (96, -118), (112, -132)])              # 北東：ダムへ
span_road([(0, 62), (0, 100), (-10, 118)])                             # 南：川辺の公園へ
span_road([(22, -60), (24, -66)])                                       # 駅前
span_road([(-130, 76), (-130, 108)], 3, 1); span_road([(-160, 76), (-160, 140)], 3, 1); span_road([(-100, 76), (-100, 108)], 3, 1)
span_road([(-186, 108), (-75, 108)], 3, 1)
span_road([(140, 80), (140, 150)], 3, 1); span_road([(170, 80), (170, 150)], 3, 1); span_road([(112, 115), (186, 115)], 3, 1)
span_road([(126, -6), (126, -64)], 5, 1); span_road([(126, -40), (188, -40)], 5, 1); span_road([(126, 24), (188, 24)], 3, 1)
span_road([(-150, 0), (-150, -48)], 3, 1); span_road([(-150, 0), (-150, 44)], 3, 1)

# ====================================================================== 鉄道（z=-92、東西）・駅・鉄橋・トンネル
RAIL_Z = (-93, -90)
TUNNEL = []
for x in range(-PLAY_HALF + 3, PLAY_HALF - 2):
    hh = G.h(x, -91)
    over_water = WATER[x + OFF, -91 + OFF]
    for z in range(-96, -86):
        if WATER[x + OFF, z + OFF]: continue
        if G.h(x, z) > 9:
            # トンネル：線路の上を空け、石レンガの内壁と天井
            kit.col(x, z, 5, 9, 'minecraft:air')
            if z in (-96, -87): kit.col(x, z, 5, 9, 'minecraft:stone_bricks')
            kit.put(x, 10, z, 'minecraft:stone_bricks'); TUNNEL.append((x, z))
        else:
            kit.col(x, z, 5, 9, 'minecraft:air', lock=False)
        cv.put(x, 4, z, 'minecraft:gravel' if -94 <= z <= -89 else 'minecraft:coarse_dirt'); G.H[x + OFF, z + OFF] = 4
        kit.claimed[x + OFF, z + OFF] = True
    if not over_water:
        for z in RAIL_Z: kit.put(x, 5, z, 'minecraft:rail[shape=east_west,waterlogged=false]')
    if TUNNEL and (x, -91) in TUNNEL and x % 8 == 0:
        kit.put(x, 9, -91, 'minecraft:lantern[hanging=true]')
# 鉄橋（川の上）：鉄骨のトラス
wx = [x for x in range(60, 160) if WATER[x + OFF, -91 + OFF]]
if wx:
    a, b = min(wx) - 3, max(wx) + 3
    for x in range(a, b + 1):
        for z in range(-96, -86):
            kit.put(x, 4, z, 'minecraft:polished_blackstone_bricks' if z in (-96, -87) else 'minecraft:spruce_planks')
            kit.col(x, z, 5, 10, 'minecraft:air'); kit.claimed[x + OFF, z + OFF] = True
        for z in RAIL_Z: kit.put(x, 5, z, 'minecraft:rail[shape=east_west,waterlogged=false]')
        for z in (-97, -86):
            kit.put(x, 4, z, 'minecraft:polished_blackstone_bricks'); kit.put(x, 5, z, 'minecraft:iron_bars'); kit.claimed[x + OFF, z + OFF] = True
            if (x - a) % 5 == 0:
                kit.col(x, z, 5, 9, 'minecraft:polished_basalt[axis=y]')
            kit.put(x, 10, z, 'minecraft:polished_blackstone_brick_slab')
        if (x - a) % 5 == 0:
            for z in range(-97, -85): kit.put(x, 10, z, 'minecraft:polished_blackstone_brick_slab')
            for yy in range(3, -6, -1):
                for z in (-95, -88):
                    if cv.get(x, yy, z) in ('minecraft:water', 'minecraft:air', 'minecraft:gravel', 'minecraft:sand'): kit.put(x, yy, z, 'minecraft:polished_blackstone_bricks')
    for x in range(a, b + 1): kit.clear_need(x, 6, -92)
    kit.bridges.append(dict(a=(a, -91), b=(b, -91), ya=4, yb=4, length=b - a, width=10, style='iron_truss', intrusion=0, bad=None))
    place((a + b) // 2, -91, '鉄橋', 'small')
    kit.reserve(a, -97, b, -86, 'rail_bridge', '鉄橋', 'building', 0, 0, force=True)
# 踏切（道が線路を渡る所は線路の上を道にする）
for x in range(-PLAY_HALF + 3, PLAY_HALF - 2):
    for z in range(-96, -86):
        if ROADMASK[x + OFF, z + OFF]:
            kit.put(x, 5, z, 'minecraft:air'); cv.put(x, 4, z, 'minecraft:gray_concrete')
if TUNNEL:
    tx = min(t[0] for t in TUNNEL); place(tx + 10, -91, '山のトンネル', 'medium')

# 駅舎・ホーム・跨線橋
STATION = place_building(-20, -84, 41, 11, 0, Pal(wall='minecraft:white_concrete', pillar='minecraft:red_concrete', band='minecraft:red_concrete', floor='minecraft:polished_andesite',
                         flat='minecraft:red_concrete', glass='minecraft:glass_pane', door='iron', stair='minecraft:polished_andesite_stairs', light='minecraft:sea_lantern'),
                         y=4, floors=1, fh=6, roof='flat', name='駅舎', kind='station', interior='hall', chests=3, win_step=4, edge=0, margin=0)
for x in range(-28, 29):
    for z in (-88, -87, -98, -97):
        kit.put(x, 4, z, 'minecraft:smooth_stone'); kit.claimed[x + OFF, z + OFF] = True
        kit.col(x, z, 5, 9, 'minecraft:air')
    # 屋根（ホームの上）
    for z in (-88, -87, -98, -97): kit.put(x, 10, z, 'minecraft:white_concrete')
    if x % 6 == 0:
        for z in (-88, -98):
            kit.col(x, z, 5, 9, 'minecraft:andesite_wall'); [kit.post(x, yy, z) for yy in range(5, 10)]
    if x % 9 == 0: kit.put(x, 9, -88, 'minecraft:lantern[hanging=true]'); kit.put(x, 9, -97, 'minecraft:lantern[hanging=true]')
for x in range(-28, 29):
    for z in (-87, -97): kit.clear_need(x, 5, z)
place(0, -82, '駅', 'large')
kit.reserve(-28, -99, 28, -96, 'platform', 'ホーム', 'cover', 0, 0, force=True)

# 駅前広場
for x in range(-17, 18):
    for z in range(-72, -64):
        if not ROADMASK[x + OFF, z + OFF]: cv.put(x, 4, z, 'minecraft:polished_andesite' if (x + z) % 2 else 'minecraft:smooth_stone')
for (x, z) in ((-12, -70), (12, -70)):
    kit.reserve(x - 1, z - 1, x + 1, z + 1, 'planter', '植え込み', 'cover', 0, 0)
    kit.box(x - 1, 5, z - 1, x + 1, 5, z + 1, 'minecraft:stone_bricks'); kit.put(x, 6, z, 'minecraft:oak_log'); kit.box(x - 1, 7, z - 1, x + 1, 8, z + 1, 'minecraft:oak_leaves[persistent=true]')
    for (a, b) in ((x - 1, z - 1), (x + 1, z - 1), (x - 1, z + 1), (x + 1, z + 1)): kit.put(a, 7, b, 'minecraft:air')
kit.reserve(-2, -71, 2, -67, 'clock', '時計台', 'cover', 0, 0)
kit.box(-1, 5, -70, 1, 12, -68, 'minecraft:red_concrete'); kit.put(0, 13, -69, 'minecraft:bell[attachment=floor,facing=north]')
for (a, b) in ((0, -71), (0, -67)): kit.put(a, 10, b, 'minecraft:white_concrete')

# ====================================================================== 中央市街地
CITY = []
def office(x0, z0, w, d, r, floors, p, name='オフィス', kind='office', chests=2, roof='terrace'):
    f = place_building(x0, z0, w, d, r, p, y=4, floors=floors, fh=4, roof=roof, roof_access=(roof == 'terrace'), name=name, kind=kind, interior='office',
                       chests=chests, win_step=3, edge=0, margin=0, back_door=True)
    if f:
        CITY.append(f)
        if roof == 'terrace':   # 屋上の設備（室外機・給水タンク）。階段の出口と穴は避ける
            H_ = floors * 4
            for (lx, lz) in ((w - 4, d - 4), (w - 7, d - 4)):
                if lx > 6 and f.get(lx, H_ + 1, lz) == 'minecraft:air' and f.get(lx + 1, H_ + 1, lz) == 'minecraft:air':
                    f.put(lx, H_ + 1, lz, 'minecraft:light_gray_concrete'); f.put(lx + 1, H_ + 1, lz, 'minecraft:iron_block')
            lx, lz = w - 3, 2
            if f.get(lx, H_ + 1, lz) == 'minecraft:air': f.put(lx, H_ + 1, lz, 'minecraft:cauldron'); f.put(lx, H_ + 2, lz, 'minecraft:light_blue_terracotta')
    return f
def storefront(x0, z0, w, d, r, p, name, kind='shop', chests=1, roof='flat', floors=1):
    f = place_building(x0, z0, w, d, r, p, y=4, floors=floors, fh=5, roof=roof, name=name, kind=kind, interior='shop', chests=chests, win_step=4, edge=0, margin=0, back_door=True)
    if f:
        col = ['red', 'orange', 'lime', 'blue', 'yellow', 'cyan', 'magenta'][sum(map(ord, name)) % 7]
        for lx in range(1, w - 1): f.put(lx, 5, d - 1, f'minecraft:{col}_concrete')          # 看板の帯
        for lx in range(w // 2 - 2, w // 2 + 3): f.put(lx, 4, d, f'minecraft:{col}_wool') if f.get(lx, 4, d) == 'minecraft:air' else None   # ひさし
        # 看板（正面の上の帯）と日よけ
        CITY.append(f)
    return f

# 北西の街区（-61..-27, -55..-5）：オフィス2棟とコンビニ
office(-60, -54, 15, 13, 0, 6, P_OFFICE[0], 'オフィスA')
office(-42, -54, 14, 12, 0, 5, P_OFFICE[1], 'オフィスB')
storefront(-60, -22, 14, 10, 0, Pal(wall='minecraft:white_concrete', pillar='minecraft:lime_concrete', band='minecraft:lime_concrete', floor='minecraft:smooth_stone', flat='minecraft:lime_concrete',
           glass='minecraft:glass_pane', door='iron', light='minecraft:sea_lantern'), 'コンビニ', 'store')
storefront(-42, -24, 14, 12, 0, Pal(wall='minecraft:orange_terracotta', pillar='minecraft:dark_oak_log', band='minecraft:dark_oak_planks', floor='minecraft:spruce_planks', flat='minecraft:dark_oak_planks',
           glass='minecraft:glass_pane', door='dark_oak', light='minecraft:lantern[hanging=true]'), 'レストラン', 'restaurant', 2)
place(-44, -30, 'オフィス街', 'small')
# 中央広場（-17..17, -55..-5）：噴水・植え込み・ベンチ・低い壁
for x in range(-17, 18):
    for z in range(-55, -4):
        if not ROADMASK[x + OFF, z + OFF]: cv.put(x, 4, z, 'minecraft:stone_bricks' if (abs(x) + abs(z + 30)) % 7 else 'minecraft:chiseled_stone_bricks')
kit.reserve(-5, -35, 5, -25, 'fountain', '噴水', 'cover', 0, 0)
for x in range(-5, 6):
    for z in range(-35, -24):
        d = math.hypot(x, z + 30)
        if 4 <= d <= 5.3: kit.put(x, 5, z, 'minecraft:stone_brick_wall')
        elif d < 4: kit.put(x, 4, z, 'minecraft:water'); kit.put(x, 3, z, 'minecraft:stone_bricks')
kit.box(-1, 5, -31, 1, 6, -29, 'minecraft:quartz_pillar'); kit.put(0, 7, -30, 'minecraft:sea_lantern')
for (x, z, L, ax) in ((-14, -10, 7, 'x'), (8, -10, 7, 'x'), (-15, -40, 6, 'z'), (14, -40, 6, 'z'), (-15, -24, 6, 'z'), (14, -24, 6, 'z')):
    mb.low_wall(kit, G, x, z, L, ax, 'minecraft:stone_bricks', 'minecraft:moss_block', 'planter')
    for i in range(L):
        cx, cz = (x + i, z) if ax == 'x' else (x, z + i)
        if i % 3 == 1: kit.put(cx, 6, cz, 'minecraft:azalea')
for (x, z) in ((-10, -15), (10, -15)): mb.tree(kit, G, x, z, 'birch', 6)
# 1.9.308：広場の北半分に「OA」のロゴ（床と同じ高さ）と、O と A の間にビーコン（光の柱で中央がわかる）
mb.oa_logo_floor(kit, 0, -45, 4, beacon=True)
kit.claimed[-16 + OFF:16 + OFF, -56 + OFF:-35 + OFF] = True
place(0, -30, '中央広場', 'medium')

# 北東の街区（27..61, -55..-5）：ショッピングモール（地下駐車場）
P_MALL = Pal(wall='minecraft:white_concrete', pillar='minecraft:light_gray_concrete', band='minecraft:cyan_terracotta', floor='minecraft:polished_diorite', flat='minecraft:light_gray_concrete',
             glass='minecraft:light_blue_stained_glass_pane', door='iron', stair='minecraft:quartz_stairs', light='minecraft:sea_lantern')
MALL = place_building(28, -54, 33, 46, 0, P_MALL, y=4, floors=2, fh=5, roof='terrace', roof_access=True, name='ショッピングモール', kind='mall', interior='none', chests=0, win_step=4, edge=0, margin=0, back_door=True, side_doors=False)
if MALL:
    f = MALL
    # 中の店：両側に店。間仕切りは外壁の窓のない列（z=9,17,25,33）だけに付ける。入口は3マス
    WALLS = (9, 17, 25, 33)
    for k in range(2):
        yb = k * 5
        for side in (0, 1):
            xa, xb, wallx = (1, 9, 10) if side == 0 else (23, 31, 22)
            for lz in range(WALLS[0], WALLS[-1] + 1): f.box(wallx, yb + 1, lz, wallx, yb + 4, lz, 'minecraft:white_concrete')
            for lz in WALLS: f.box(xa, yb + 1, lz, xb, yb + 4, lz, 'minecraft:white_concrete')
            for si, (z1, z2) in enumerate(zip(WALLS, WALLS[1:])):
                mz = (z1 + z2) // 2
                f.box(wallx, yb + 1, mz - 1, wallx, yb + 3, mz + 1, 'minecraft:air')
                for lz in (mz - 1, mz, mz + 1):
                    kit.clear_need(*f.at(wallx - 1, yb + 1, lz)); kit.clear_need(*f.at(wallx + 1, yb + 1, lz))
                cx = 2 if side == 0 else 30
                for lz in range(z1 + 2, z2 - 1, 2): f.put(cx, yb + 1, lz, 'minecraft:barrel[facing=up]')
                xw, yw, zw = f.at(cx + (3 if side == 0 else -3), yb + 1, z2 - 2)
                kit.chest(xw, yw, zw, f.dir('north'), rich=(k == 1 and si == 1 and side == 0))
        for lx in range(4, 30, 6):
            for lz in range(6, 42, 6):
                if f.get(lx, yb + 5, lz) != 'minecraft:air' and f.get(lx, yb + 4, lz) == 'minecraft:air': f.put(lx, yb + 4, lz, 'minecraft:sea_lantern')
    # 吹き抜け（2階の床の真ん中）と手すり（角は柱）
    for lx in range(13, 20):
        for lz in range(14, 28): f.put(lx, 5, lz, 'minecraft:air')
    for (lx, lz) in ((12, 13), (20, 13), (12, 28), (20, 28)): f.put(lx, 6, lz, 'minecraft:quartz_pillar')
    for lx in range(13, 20):
        for lz in (13, 28): kit.window(f, lx, 6, lz, 'x')
    for lz in range(14, 28):
        for lx in (12, 20): kit.window(f, lx, 6, lz, 'z')
    f.box(15, 1, 19, 17, 1, 22, 'minecraft:quartz_block'); f.put(16, 2, 20, 'minecraft:azalea'); f.put(16, 2, 21, 'minecraft:flowering_azalea')
    # 地下駐車場（床 y=-2、天井 y=3）：モールの中の階段（南東の角）から下りる
    PY = -2
    c1 = f.at(1, 0, 1); c2 = f.at(31, 0, 44)
    xa, xb = sorted((c1[0], c2[0])); za, zb = sorted((c1[2], c2[2]))
    kit.box(xa - 1, PY - 1, za - 1, xb + 1, PY + 5, zb + 1, 'minecraft:stone')
    kit.box(xa, PY, za, xb, PY, zb, 'minecraft:smooth_stone')
    kit.box(xa, PY + 1, za, xb, PY + 4, zb, 'minecraft:air')
    for x in range(xa + 4, xb - 1, 6):
        for z in range(za + 4, zb - 1, 7):
            kit.col(x, z, PY + 1, PY + 4, 'minecraft:light_gray_concrete')
    for x in range(xa + 2, xb, 5):
        for z in range(za + 2, zb, 6):
            if cv.get(x, PY + 4, z) == 'minecraft:air': kit.put(x, PY + 5, z, 'minecraft:sea_lantern')
    GP = type('G', (), {'h': staticmethod(lambda x, z: PY)})()
    for i, z in enumerate(range(za + 6, zb - 8, 8)):
        for j_, x in enumerate((xa + 1, xb - 5)):
            if (i + j_) % 3 != 2: mb.car(kit, GP, x, z, 'x', ['red', 'blue', 'white', 'black', 'yellow', 'gray'][(i + j_) % 6])
    # 階段：ローカル x=28..24（上から下へ西向きに下る）、z=42,43
    for lz in (42, 43):
        for i in range(6):
            # 1.9.311：ローカルの y は f.y0(=4) からの相対。段 i の階段はローカル -i（1階の床と同じ高さから、駐車場の床の1つ上まで6段）。
            # 以前は1段低く（-1-i）置き、詰めた石（ローカル 3-i まで）が階段の上に残って、頭がつかえて1階へ上がれなかった
            lx = 28 - i
            f.box(lx, -6, lz, lx, -i - 1, lz, 'minecraft:stone')
            f.put(lx, -i, lz, 'minecraft:quartz_stairs[facing=east,half=bottom,shape=straight]')
            f.box(lx, -i + 1, lz, lx, 4, lz, 'minecraft:air')
            for h in (1, 2): kit.need_clear.add(f.at(lx, -i + h, lz))
        f.box(23, -6, lz, 23, -7, lz, 'minecraft:smooth_stone')
    kit.chest(xa + 2, PY + 1, zb - 2, 'north'); kit.chest(xb - 3, PY + 1, za + 1, 'south', rich=True)
    place(44, -30, 'ショッピングモール', 'medium')
place(0, 0, '中央市街地', 'large')

# 南西の街区（-61..-27, 5..57）：アパート・飲食店・本屋
office(-60, 6, 14, 12, 0, 4, P_OFFICE[2], 'アパート', 'apartment', 2, 'gable')
office(-42, 6, 14, 12, 0, 3, P_HOUSE[1], 'アパート', 'apartment', 2, 'hip')
storefront(-60, 26, 13, 10, 0, Pal(wall='minecraft:red_terracotta', pillar='minecraft:dark_oak_log', band='minecraft:dark_oak_planks', floor='minecraft:dark_oak_planks', flat='minecraft:dark_oak_planks',
           glass='minecraft:glass_pane', door='dark_oak', light='minecraft:lantern[hanging=true]'), 'ラーメン屋', 'restaurant')
storefront(-44, 26, 16, 10, 0, P_OFFICE[3], '本屋', 'shop', 2, 'flat', 2)
storefront(-60, 42, 15, 12, 0, Pal(wall='minecraft:light_gray_terracotta', pillar='minecraft:stone_bricks', band='minecraft:stone_bricks', floor='minecraft:oak_planks', flat='minecraft:stone_bricks',
           glass='minecraft:glass_pane', door='oak'), '喫茶店', 'cafe')
for (x, z) in ((-40, 44), (-32, 48)): mb.car(kit, G, x, z, 'x', ['blue', 'white'][x % 2])
mb.crates(kit, G, -34, 52)
place(-44, 30, '商店街', 'small')
# 南の中央街区（-17..17, 5..57）：高層オフィスと銀行
office(-16, 6, 17, 15, 0, 8, P_OFFICE[1], '高層オフィス', 'tower', 3)
storefront(4, 6, 13, 12, 0, Pal(wall='minecraft:quartz_block', pillar='minecraft:quartz_pillar', band='minecraft:chiseled_quartz_block', floor='minecraft:polished_diorite', flat='minecraft:quartz_block',
           glass='minecraft:glass_pane', door='iron', light='minecraft:sea_lantern'), '銀行', 'bank', 2)
storefront(-16, 30, 14, 11, 0, P_OFFICE[3], '病院', 'clinic', 2, 'flat', 2)
storefront(3, 30, 14, 12, 0, Pal(wall='minecraft:blue_terracotta', pillar='minecraft:smooth_stone', band='minecraft:smooth_stone', floor='minecraft:smooth_stone', flat='minecraft:smooth_stone',
           glass='minecraft:glass_pane', door='iron', light='minecraft:sea_lantern'), '警察署', 'police', 2)
for (x, z, ax) in ((-14, 48, 'x'), (-6, 52, 'x'), (6, 48, 'z'), (12, 49, 'x')): mb.car(kit, G, x, z, ax, ['black', 'white', 'gray', 'red'][abs(x) % 4])
place(0, 30, 'ビジネス街', 'small')
# 南東の街区（27..61, 5..57）：ホテル・駐車場
office(28, 6, 18, 13, 0, 6, P_OFFICE[3], 'ホテル', 'hotel', 3)
office(48, 6, 13, 12, 0, 3, P_OFFICE[2], 'アパート', 'apartment', 2, 'gable')
for i, (x, z) in enumerate([(30, 30), (36, 30), (42, 30), (48, 30), (30, 42), (36, 42), (48, 42), (54, 30)]):
    mb.car(kit, G, x, z, 'z', ['red', 'blue', 'white', 'black', 'yellow', 'green', 'gray', 'orange'][i])
mb.van(kit, G, 42, 48, 'x', 'white')
for x in range(28, 61):
    for z in range(28, 57):
        if not kit.claimed[x + OFF, z + OFF] and not ROADMASK[x + OFF, z + OFF]: cv.put(x, 4, z, 'minecraft:gray_concrete' if (x - 28) % 6 else 'minecraft:white_concrete')
place(44, 30, '駐車場', 'small')

# 下水道：市街地の下を南北に（マンホールのはしご）→ 川の土手の出口
SEW_Y = -3
sew = [(0, z) for z in range(-58, 120)]
for (x, z) in sew:
    for dx in range(-2, 3):
        kit.col(x + dx, z, SEW_Y, SEW_Y + 3, 'minecraft:air')
        kit.put(x + dx, SEW_Y - 1, z, 'minecraft:mossy_stone_bricks' if (z + dx) % 5 else 'minecraft:stone_bricks')
        kit.put(x + dx, SEW_Y + 4, z, 'minecraft:stone_bricks')
    for dx in (-3, 3): kit.col(x + dx, z, SEW_Y - 1, SEW_Y + 4, 'minecraft:stone_bricks')
    kit.put(x, SEW_Y, z, 'minecraft:water') if False else None
    if z % 10 == 0: kit.put(x - 2, SEW_Y + 3, z, 'minecraft:lantern[hanging=true]')
for (x, z) in sew:
    for dx in range(-2, 3): kit.clear_need(x + dx, SEW_Y, z) if dx in (-1, 1) else None
# 出口：川の土手（北岸）へ階段で上がる
ex = 0
ez = max(z for (_, z) in sew)
for i in range(1, 10):
    z = ez + i; y = SEW_Y + i
    if WATER[ex + OFF, z + OFF]: break
    for dx in range(-2, 3):
        kit.put(ex + dx, y - 1, z, 'minecraft:stone_bricks'); kit.col(ex + dx, z, y, y + 3, 'minecraft:air')
    for dx in (-3, 3): kit.col(ex + dx, z, y - 1, y + 3, 'minecraft:stone_bricks')
    if y >= G.h(ex, z): break
    for dx in range(-2, 3): kit.put(ex + dx, y + 4, z, 'minecraft:stone_bricks')
# マンホール（はしご）
for z in (-55, 3, 59):
    for y in range(SEW_Y, 5): kit.put(2, y, z, 'minecraft:ladder[facing=west,waterlogged=false]')
    kit.put(3, SEW_Y + 4, z, 'minecraft:stone_bricks')
    for y in range(SEW_Y + 4, 5): kit.put(3, y, z, 'minecraft:stone_bricks')
    kit.put(2, 5, z, 'minecraft:air')
for z in (-20, 40, 100): kit.chest(-2, SEW_Y, z, 'east')
place(0, 110, '下水道の出口', 'small')

# ====================================================================== ダムと貯水池
DAM_Z = (-148, -144); DAM_Y = 22
# 管理塔（下流側の西：地面から堤の高さまで階段）
TW = place_building(112, -140, 11, 10, 2, Pal(wall='minecraft:light_gray_concrete', pillar='minecraft:smooth_stone', band='minecraft:smooth_stone', floor='minecraft:smooth_stone', flat='minecraft:smooth_stone',
                    glass='minecraft:glass_pane', door='iron', stair='minecraft:stone_brick_stairs', light='minecraft:sea_lantern'),
                    y=DAM_Y - 16, floors=4, fh=4, roof='terrace', roof_access=True, name='ダムの管理塔', kind='dam_tower', interior='office', chests=2, edge=0)
for x in range(112, 169):
    for z in range(DAM_Z[0], DAM_Z[1] + 1):
        kit.col(x, z, -2, DAM_Y - 1, 'minecraft:smooth_stone' if z != DAM_Z[1] else 'minecraft:light_gray_concrete')
        kit.put(x, DAM_Y, z, 'minecraft:polished_andesite'); kit.col(x, z, DAM_Y + 1, DAM_Y + 6, 'minecraft:air')
        G.H[x + OFF, z + OFF] = DAM_Y; kit.claimed[x + OFF, z + OFF] = True
    for z in (DAM_Z[0] - 1, DAM_Z[1] + 1):
        kit.put(x, DAM_Y, z, 'minecraft:polished_andesite'); kit.put(x, DAM_Y + 1, z, 'minecraft:andesite_wall'); kit.claimed[x + OFF, z + OFF] = True
        kit.col(x, z, -2, DAM_Y - 1, 'minecraft:smooth_stone')
    for z in range(DAM_Z[0], DAM_Z[1] + 1): kit.clear_need(x, DAM_Y + 1, z) if z == -146 else None
    if x % 8 == 0: kit.lamp(x, DAM_Y + 1, DAM_Z[1], 'minecraft:andesite_wall')
# 堤の両端は山へつながる（端を山の斜面まで埋める）
for x in list(range(104, 112)) + list(range(169, 177)):
    for z in range(DAM_Z[0] - 1, DAM_Z[1] + 2):
        if G.h(x, z) < DAM_Y:
            kit.col(x, z, G.h(x, z) + 1, DAM_Y, 'minecraft:stone'); G.H[x + OFF, z + OFF] = DAM_Y
        kit.col(x, z, G.h(x, z) + 1, G.h(x, z) + 6, 'minecraft:air', lock=False)
# 1.9.311：貯水池から上がれるように、堤の内側（北面）にはしごを3本。堤の上の手すりははしごの所だけ空ける
for x in (122, 140, 158):
    zl = DAM_Z[0] - 2
    for yy in range(13, DAM_Y + 1):
        kit.put(x, yy, zl, 'minecraft:ladder[facing=north,waterlogged=%s]' % ('true' if yy <= 20 else 'false'), lock=False)
    kit.put(x, DAM_Y + 1, DAM_Z[0] - 1, 'minecraft:air', lock=False)
# 放水口（滝）：堤の下流側の上から水を落とす（水源は一番上の列だけ）
for x in range(138, 143):
    kit.put(x, DAM_Y - 3, DAM_Z[1] + 1, 'minecraft:water')
# 管理塔の屋上から堤の上へ渡る通路
if TW:
    tx = TW.at(5, 0, 0)[0]
    for z in range(-142, -139):
        kit.put(tx, DAM_Y, z, 'minecraft:polished_andesite'); kit.col(tx, z, DAM_Y + 1, DAM_Y + 3, 'minecraft:air'); kit.clear_need(tx, DAM_Y + 1, z)
place(140, -160, 'ダムと貯水池', 'large')

# ====================================================================== 工業地区（東：x 118..188, z -70..34）
P_WARE = [Pal(wall='minecraft:light_gray_concrete', pillar='minecraft:gray_concrete', band='minecraft:gray_concrete', floor='minecraft:smooth_stone', roof='minecraft:cut_copper_stairs',
              roof_full='minecraft:cut_copper', roof_slab='minecraft:cut_copper_slab', door='iron', light='minecraft:sea_lantern', flat='minecraft:gray_concrete'),
          Pal(wall='minecraft:brown_terracotta', pillar='minecraft:dark_oak_log', band='minecraft:stone_bricks', floor='minecraft:smooth_stone', roof='minecraft:deepslate_tile_stairs',
              roof_full='minecraft:deepslate_tiles', roof_slab='minecraft:deepslate_tile_slab', door='iron', light='minecraft:lantern[hanging=true]', flat='minecraft:stone_bricks')]
def warehouse(x0, z0, w, d, r, p, name='倉庫'):
    f = place_building(x0, z0, w, d, r, p, floors=1, fh=7, roof='gable', name=name, kind='warehouse', interior='none', chests=2, win_step=5, edge=6, back_door=True)
    if not f: return None
    # 棚の列（2マスの通路）
    for lx in range(3, w - 3, 4):
        for lz in range(2, d - 3):
            if lz in (d // 2, d // 2 - 1): continue
            f.put(lx, 1, lz, 'minecraft:barrel[facing=up]'); f.put(lx, 2, lz, 'minecraft:spruce_planks' if lz % 2 else 'minecraft:barrel[facing=up]')
            f.put(lx, 3, lz, 'minecraft:spruce_slab')
    for lx in range(2, w - 2, 4): f.put(lx, 6, d // 2, 'minecraft:sea_lantern') if f.get(lx, 7, d // 2) != 'minecraft:air' else None
    return f
warehouse(132, -66, 22, 14, 0, P_WARE[0], '倉庫1'); warehouse(160, -66, 22, 14, 0, P_WARE[1], '倉庫2')
warehouse(132, -34, 20, 13, 0, P_WARE[1], '倉庫3')
# 工場と煙突
FAC = place_building(156, -33, 26, 16, 0, P_WARE[0], floors=1, fh=6, roof='flat', name='工場', kind='factory', interior='factory', chests=3, win_step=4, edge=6, back_door=True)
if FAC:
    cx, _, cz = FAC.at(22, 0, 3)
    yb = FAC.y0 + 6
    for y in range(yb + 1, yb + 18):
        for (dx, dz) in ((-1, -1), (0, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (0, 1), (1, 1)):
            kit.put(cx + dx, y, cz + dz, 'minecraft:bricks' if (y // 3) % 3 else 'minecraft:red_nether_bricks')
    kit.put(cx, yb + 18, cz, 'minecraft:campfire[lit=true,signal_fire=true,facing=north,waterlogged=false]') if False else None
    mb.pipe_run(kit, G, 158, -15, 10, 'x'); mb.pipe_run(kit, G, 172, -15, 8, 'x')
# コンテナ置き場
cols_ = ['blue', 'red', 'green', 'orange', 'white', 'cyan', 'yellow', 'brown']
k = 0
for gx in range(0, 4):
    for gz in range(0, 3):
        x0 = 132 + gx * 13; z0 = 1 + gz * 7
        f = mb.container(kit, G, x0, z0, 'x', cols_[k % len(cols_)], stack=1 + (k % 3 == 0))
        if f and k % 2 == 0:
            xx, yy, zz = f.at(3, 1, 1); kit.chest(xx, yy, zz, f.dir('east'))
        k += 1
place(155, -20, '工業地区', 'large')
# 工事現場（鉄骨の建物とクレーン）
CS = (130, 30)
if kit.reserve(CS[0], CS[1], CS[0] + 22, CS[1] + 14, 'construction', '工事現場', 'building', 1, 6):
    y = site_y(CS[0], CS[1], CS[0] + 22, CS[1] + 14)
    level_site(kit, G, CS[0], CS[1], CS[0] + 22, CS[1] + 14, y, top='minecraft:coarse_dirt', margin=3)
    for x in range(CS[0], CS[0] + 23):
        for z in range(CS[1], CS[1] + 15): cv.put(x, y, z, 'minecraft:coarse_dirt' if (x * 7 + z) % 5 else 'minecraft:gravel')
    bx, bz = CS[0] + 3, CS[1] + 3
    for fl in range(3):
        yy = y + fl * 5
        kit.box(bx, yy, bz, bx + 12, yy, bz + 8, 'minecraft:smooth_stone' if fl else 'minecraft:stone')
        for (a, b) in ((0, 0), (12, 0), (0, 8), (12, 8), (6, 0), (6, 8)):
            kit.col(bx + a, bz + b, yy + 1, yy + 4, 'minecraft:iron_block' if fl < 2 else 'minecraft:light_gray_concrete')
    for fl in range(2):   # 床を全部置いてから、足場の階段と上の床の穴
        yy = y + fl * 5
        for i in range(5):
            kit.put(bx + 2 + i, yy + 1 + i, bz + 1, 'minecraft:stone_brick_stairs[facing=east,half=bottom,shape=straight]')
            kit.col(bx + 2 + i, bz + 1, yy + 2 + i, yy + 4 + i, 'minecraft:air')
            for h in (1, 2): kit.need_clear.add((bx + 2 + i, yy + 1 + i + h, bz + 1))
        kit.clear_need(bx + 7, yy + 6, bz + 1)
    kit.chest(bx + 9, y + 11, bz + 5, 'west', rich=True); kit.chest(bx + 9, y + 1, bz + 4, 'west')
    # クレーン
    cx, cz = CS[0] + 19, CS[1] + 11
    for yy in range(y + 1, y + 26):
        kit.put(cx, yy, cz, 'minecraft:yellow_concrete'); kit.put(cx + 1, yy, cz, 'minecraft:ladder[facing=east,waterlogged=false]') if False else None
    for i in range(-20, 7): kit.put(cx + i, y + 26, cz, 'minecraft:yellow_concrete' if i % 3 else 'minecraft:yellow_terracotta')
    for yy in range(y + 18, y + 26): kit.put(cx - 16, yy, cz, 'minecraft:iron_chain[axis=y]')
    kit.put(cx - 16, y + 17, cz, 'minecraft:iron_block')
    for (x, z) in ((CS[0] + 1, CS[1] + 13), (CS[0] + 16, CS[1] + 1)): mb.crates(kit, G, x, z, 4, 'minecraft:stripped_spruce_log[axis=x]', 'materials')
    place(CS[0] + 11, CS[1] + 7, '工事現場', 'medium')

# ====================================================================== 農村（西）
P_FARM = Pal(wall='minecraft:red_terracotta', pillar='minecraft:stripped_spruce_log', band='minecraft:spruce_planks', floor='minecraft:spruce_planks', roof='minecraft:dark_oak_stairs',
             roof_full='minecraft:dark_oak_planks', roof_slab='minecraft:dark_oak_slab', door='spruce', light='minecraft:lantern[hanging=true]')
place_building(-176, -46, 17, 12, 0, P_FARM, floors=1, fh=6, roof='gable', name='納屋', kind='barn', interior='hall', chests=2, path_to=(-150, -40))
place_building(-132, -46, 15, 11, 0, P_FARM, floors=1, fh=6, roof='gable', name='納屋', kind='barn', interior='hall', chests=2, path_to=(-150, -40))
place_building(-174, 20, 11, 9, 0, P_HOUSE[5], floors=2, roof='gable', name='農家', kind='farmhouse', chests=2, path_to=(-160, 0))
place_building(-134, 20, 10, 9, 2, P_HOUSE[0], floors=1, roof='gable', name='農家', kind='farmhouse', chests=1, path_to=(-140, 0))
# 温室
GH = place_building(-118, 34, 13, 9, 0, Pal(wall='minecraft:glass', pillar='minecraft:white_concrete', band='minecraft:white_concrete', floor='minecraft:dirt_path', flat='minecraft:glass',
                    glass='minecraft:glass_pane', door='birch', roof='minecraft:quartz_stairs', roof_full='minecraft:glass', roof_slab='minecraft:quartz_slab'), floors=1, roof='gable',
                    name='温室', kind='greenhouse', interior='none', chests=1)
def silo(x, z, h=14):
    if not kit.reserve(x - 3, z - 3, x + 3, z + 3, 'silo', 'サイロ', 'building', 1): return
    y = G.h(x, z)
    for yy in range(y + 1, y + h):
        for dx in range(-3, 4):
            for dz in range(-3, 4):
                d = math.hypot(dx, dz)
                if 2.2 <= d < 3.2: kit.put(x + dx, yy, z + dz, 'minecraft:white_terracotta' if (yy // 2) % 2 else 'minecraft:light_gray_terracotta')
    for dx in range(-3, 4):
        for dz in range(-3, 4):
            if math.hypot(dx, dz) < 3.2: kit.put(x + dx, y + h, z + dz, 'minecraft:cut_copper'); kit.put(x + dx, y, z + dz, 'minecraft:stone')
    kit.put(x, y + h + 1, z, 'minecraft:cut_copper_slab')
    # 入口（南）
    kit.door(Frame(kit, x, y, z + 3, 1, 1, 0), 0, 1, 0, 'south', 'spruce')
    kit.put(x, y, z + 4, 'minecraft:stone'); kit.col(x, z + 4, y + 1, y + 3, 'minecraft:air')
    kit.chest(x, y + 1, z - 1, 'south')
silo(-136, -8); silo(-112, -30)
def windmill(x, z):
    if not kit.reserve(x - 4, z - 4, x + 4, z + 4, 'windmill', '風車', 'building', 1): return
    y = site_y(x - 3, z - 3, x + 3, z + 3); level_site(kit, G, x - 4, z - 4, x + 4, z + 4, y, margin=2)
    f = building(kit, x - 3, z - 3, 7, 7, 0, y, Pal(wall='minecraft:white_terracotta', pillar='minecraft:stripped_spruce_log', band='minecraft:spruce_planks', roof='minecraft:spruce_stairs',
                 roof_full='minecraft:spruce_planks', roof_slab='minecraft:spruce_slab', door='spruce'), floors=1, fh=6, roof='hip', kind='windmill', interior='none', chests=1, reserve=False)
    hx, hz = x, z - 4; hy = y + 8
    kit.put(hx, hy, hz, 'minecraft:stripped_spruce_log[axis=z]'); kit.post(hx, hy, hz)
    for i in range(1, 6):
        for (dx, dy) in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            px_, py_ = hx + dx * i, hy + dy * i
            if py_ <= y + 2: continue
            kit.put(px_, py_, hz - 1, 'minecraft:stripped_spruce_log[axis=x]' if i == 1 else 'minecraft:white_wool')
            if i >= 2:
                sx_, sy_ = (px_ + dy, py_ - dx)
                if sy_ > y + 2: kit.put(sx_, sy_, hz - 1, 'minecraft:white_wool')
windmill(-180, -12); windmill(-120, -10)
# 畑
def field(x1, z1, x2, z2, crop):
    if not kit.reserve(x1, z1, x2, z2, 'field', '畑', 'area', 0): return
    y = site_y(x1, z1, x2, z2); level_site(kit, G, x1, z1, x2, z2, y, margin=2)
    for x in range(x1, x2 + 1):
        for z in range(z1, z2 + 1):
            if (x - x1) % 5 == 2: cv.put(x, y, z, 'minecraft:water'); kit.put(x, y + 1, z, 'minecraft:air', lock=False)
            else: cv.put(x, y, z, 'minecraft:farmland[moisture=7]'); cv.put(x, y + 1, z, f'minecraft:{crop}[age=7]')
    garden_fence(x1 - 1, z1 - 1, x2 + 1, z2 + 1, ((x1 + x2) // 2, z2 + 1), 'minecraft:spruce_fence')
field(-186, -28, -164, -18, 'wheat'); field(-140, -28, -126, -18, 'carrots'); field(-186, 32, -176, 44, 'potatoes'); field(-112, 8, -100, 22, 'wheat')
for (x, z) in ((-160, -18), (-168, 8), (-120, 4), (-142, 10), (-178, 2)): mb.hay(kit, G, x, z)
place(-150, -5, '農村', 'large')

# ====================================================================== 住宅街（南西）と学校
HOUSES = []
HOUSE_PLANS = [  # (w, d, floors, roof)
    (9, 7, 1, 'gable'), (11, 9, 2, 'gable'), (12, 10, 2, 'terrace'), (10, 10, 2, 'hip'), (13, 8, 1, 'hip'), (9, 9, 2, 'gable'), (10, 8, 1, 'gable'), (12, 9, 2, 'hip')]
def house_lot(x0, z0, r, plan, pal, road_pt):
    w, d, fl, roof = plan
    f = place_building(x0, z0, w, d, r, pal, floors=fl, roof=roof, roof_access=(roof == 'terrace'), name='家', kind='house', interior='house', chests=1, back_door=False, path_to=road_pt)
    if not f: return None
    HOUSES.append((f, w, d))
    # 煙突（切妻・寄棟の家）
    if roof != 'terrace':
        cx, cz = f.xz(1, 1); yt = f.y0 + fl * 4 + max(w, d) // 2 + 2
        cells = {(cx, yy, cz) for yy in range(f.y0 + fl * 4 + 1, yt)}
        for c in cells: kit.put(*c, 'minecraft:bricks')
        kit.roofs[:] = [r_ for r_ in kit.roofs if r_[:3] not in cells]
    # 玄関のひさし（扉の上に板）
    dxl = w // 2
    for a in (dxl - 1, dxl, dxl + 1): f.put(a, 4 if fl == 1 else 4, d, pal.roof_slab) if True else None
    # 庭：柵で囲む（扉の前にゲート）
    bx1, bz1, bx2, bz2 = f.bbox()
    fx, _, fz = f.at(dxl, 0, d + 2)
    return f
def house_row(zr, half, xs, skip=(), seed=0):
    """道の両側に家を並べる（幅に合わせて詰める。間は3マス以上）。"""
    n = 0
    x_start, x_end = xs.start, xs.stop
    for side in (0, 1):
        xr = x_start; i = 0
        while xr < x_end:
            plan = HOUSE_PLANS[(i * 3 + side * 5 + seed) % len(HOUSE_PLANS)]; pal = P_HOUSE[(i * 5 + side * 3 + seed) % len(P_HOUSE)]
            w, d, fl, roof = plan
            i += 1
            if any(a <= xr <= b or a <= xr + w <= b for a, b in skip): xr += 4; continue
            if xr + w > x_end: break
            if side == 0: z0, r = zr - half - 3 - (d - 1), 0
            else: z0, r = zr + half + 3, 2
            f = house_lot(xr, z0, r, plan, pal, (xr + w // 2, zr - half - 1 if side == 0 else zr + half + 1))
            if f is not None: n += 1; xr += w + 4
            else: xr += 3
    return n
print('houses SW', house_row(76, 3, range(-186, -96, 15), seed=1) + house_row(108, 2, range(-186, -80, 15), skip=((-136, -88),), seed=4))
place(-130, 96, '住宅街', 'large')
# 学校（-126..-86, 112..148）：校舎（3階）・体育館・校庭
SC = place_building(-132, 114, 30, 11, 0, Pal(wall='minecraft:white_concrete', pillar='minecraft:light_gray_concrete', band='minecraft:light_gray_concrete', floor='minecraft:birch_planks',
                    flat='minecraft:light_gray_concrete', glass='minecraft:glass_pane', door='birch', stair='minecraft:birch_stairs', light='minecraft:sea_lantern'),
                    floors=3, fh=4, roof='terrace', roof_access=True, name='学校', kind='school', interior='office', chests=4, win_step=3, edge=6, back_door=True)
GYM = place_building(-132, 129, 18, 13, 0, Pal(wall='minecraft:light_gray_concrete', pillar='minecraft:white_concrete', band='minecraft:white_concrete', floor='minecraft:oak_planks',
                     roof='minecraft:cut_copper_stairs', roof_full='minecraft:cut_copper', roof_slab='minecraft:cut_copper_slab', door='iron', light='minecraft:sea_lantern'),
                     floors=1, fh=7, roof='gable', name='体育館', kind='gym', interior='none', chests=2, win_step=4, edge=6)
if kit.reserve(-110, 129, -88, 146, 'field', '校庭', 'area', 1, 6):
    for x in range(-110, -87):
        for z in range(129, 147): cv.put(x, G.h(x, z), z, 'minecraft:coarse_dirt' if x in (-110, -88) or z in (129, 146) else 'minecraft:grass_block')
    for (gz, fc) in ((129, 'south'), (145, 'north')):
        gzz = gz if gz == 129 else 146
        for x in range(-101, -96): kit.put(x, G.h(x, gzz) + 3, gzz, 'minecraft:white_concrete')
        for x in (-101, -97): kit.col(x, gzz, G.h(x, gzz) + 1, G.h(x, gzz) + 2, 'minecraft:white_concrete')
place(-106, 128, '学校', 'medium')

# 東の住宅街（南東 x 104..188, z 80..150）
print('houses SE', house_row(80, 3, range(102, 188, 15), skip=((131, 146), (161, 176)), seed=2) + house_row(115, 2, range(102, 188, 15), skip=((131, 146), (161, 176)), seed=7))
place(146, 110, '東の住宅街', 'medium')
# 給水塔
def water_tower(x, z):
    if not kit.reserve(x - 4, z - 4, x + 4, z + 4, 'water_tower', '給水塔', 'building', 1, 6): return
    y = G.h(x, z)
    for (dx, dz) in ((-3, -3), (3, -3), (-3, 3), (3, 3)): kit.col(x + dx, z + dz, y + 1, y + 14, 'minecraft:iron_block')
    for yy in range(y + 15, y + 21):
        for dx in range(-4, 5):
            for dz in range(-4, 5):
                d = math.hypot(dx, dz)
                if d < 4.3 and (d > 3.2 or yy in (y + 15, y + 20)): kit.put(x + dx, yy, z + dz, 'minecraft:light_blue_terracotta' if yy != y + 20 else 'minecraft:cut_copper')
    for yy in range(y + 1, y + 15): kit.put(x, yy, z - 3, 'minecraft:ladder[facing=north,waterlogged=false]') if False else None
water_tower(176, 136)
place(176, 136, '給水塔', 'small')
# ガソリンスタンド（南東の道ぞい）
GS = place_building(118, 92 - 2, 11, 8, 2, Pal(wall='minecraft:white_concrete', pillar='minecraft:red_concrete', band='minecraft:red_concrete', floor='minecraft:smooth_stone', flat='minecraft:red_concrete',
                    glass='minecraft:glass_pane', door='iron', light='minecraft:sea_lantern'), floors=1, roof='flat', name='ガソリンスタンド', kind='gas_station', interior='shop', chests=1)
place(122, 92, 'ガソリンスタンド', 'small')

# ====================================================================== 森林公園（北西）
for t in range(1100):
    x, z = int(rng.integers(-196, -96)), int(rng.integers(-196, -102))
    if math.hypot(x + 150, z + 150) > 62 or rng.random() < 0.35: continue
    mb.tree(kit, G, x, z, ['oak', 'birch', 'spruce', 'dark'][int(rng.integers(0, 4))])
def cabin(x0, z0, r):
    return place_building(x0, z0, 9, 7, r, Pal(wall='minecraft:spruce_planks', pillar='minecraft:spruce_log', band='minecraft:stripped_spruce_log', floor='minecraft:spruce_planks',
                          roof='minecraft:spruce_stairs', roof_full='minecraft:spruce_planks', roof_slab='minecraft:spruce_slab', door='spruce'), floors=1, roof='gable', name='丸太小屋', kind='cabin', chests=1, edge=10)
for (x, z, r) in ((-176, -176, 0), (-150, -184, 0), (-126, -168, 1), (-180, -140, 3), (-140, -128, 2), (-112, -186, 0)): cabin(x, z, r)
# 展望台（森の中）
def lookout(x, z, h=12):
    if not kit.reserve(x - 2, z - 2, x + 3, z + 3, 'lookout', '展望台', 'building', 2, 8): return
    y = G.h(x, z)
    for (dx, dz) in ((0, 0), (3, 0), (0, 3), (3, 3)): kit.col(x + dx, z + dz, y + 1, y + h, 'minecraft:stripped_spruce_log')
    kit.box(x - 1, y + h + 1, z - 1, x + 4, y + h + 1, z + 4, 'minecraft:spruce_planks')
    for yy in range(y + 1, y + h + 2): kit.put(x + 1, yy, z + 1, 'minecraft:ladder[facing=south,waterlogged=false]') if False else None
    # はしご（中の柱に沿って）
    kit.col(x + 1, z + 2, y + 1, y + h, 'minecraft:spruce_planks')
    for yy in range(y + 1, y + h + 2): kit.put(x + 1, yy, z + 1, 'minecraft:ladder[facing=north,waterlogged=false]')
    for a in range(-1, 5):
        for b in (-1, 4):
            kit.put(x + a, y + h + 2, z + b, 'minecraft:spruce_fence'); kit.put(x + b, y + h + 2, z + a, 'minecraft:spruce_fence')
    kit.put(x + 1, y + h + 2, z + 1, 'minecraft:air')
    kit.box(x - 1, y + h + 4, z - 1, x + 4, y + h + 4, z + 4, 'minecraft:spruce_slab')
    for (dx, dz) in ((-1, -1), (4, -1), (-1, 4), (4, 4)): kit.col(x + dx, z + dz, y + h + 2, y + h + 3, 'minecraft:spruce_fence')
    kit.chest(x + 2, y + h + 2, z + 2, 'west')
lookout(-150, -150); lookout(-104, -110, 10)
for (x, z) in ((-162, -164), (-132, -150), (-170, -120)):
    if kit.reserve(x - 2, z - 2, x + 2, z + 2, 'tent', 'テント', 'cover', 1):
        y = G.h(x, z)
        for i in range(-2, 3):
            for k_ in range(0, 3 - abs(i)):
                pass
        for dz in range(-1, 2):
            kit.put(x - 1, y + 1, z + dz, 'minecraft:white_wool'); kit.put(x + 1, y + 1, z + dz, 'minecraft:white_wool'); kit.put(x, y + 2, z + dz, 'minecraft:white_wool')
        kit.put(x, y, z + 2, 'minecraft:campfire[lit=false,signal_fire=false,facing=north,waterlogged=false]') if False else None
place(-150, -150, '森林公園', 'medium')
place(-160, -165, 'キャンプ場', 'small')

# ====================================================================== 採石場（北：中心 10,-160）
QC = (10, -160)
if kit.reserve(QC[0] - 30, QC[1] - 24, QC[0] + 30, QC[1] + 24, 'quarry', '採石場', 'area', 0, 6):
    for x in range(QC[0] - 30, QC[0] + 31):
        for z in range(QC[1] - 24, QC[1] + 25):
            e = max(abs(x - QC[0]) / 30, abs(z - QC[1]) / 24)
            if e > 1: continue
            step = int((1 - e) * 7)   # 1マスずつの段々（跳んで上り下りできる）
            y = G.h(x, z) - step
            if step == 0: continue
            kit.col(x, z, y + 1, G.h(x, z) + 6, 'minecraft:air', lock=False)
            cv.put(x, y, z, 'minecraft:stone' if (x + z) % 3 else 'minecraft:andesite'); kit.col(x, z, y - 3, y - 1, 'minecraft:stone', lock=False)
            G.H[x + OFF, z + OFF] = y
    # 段の間の坂（東西に）
    for i in range(10):
        for z in range(QC[1] - 1, QC[1] + 2):
            pass
    for (x, z) in ((QC[0] - 6, QC[1] - 3), (QC[0] + 4, QC[1] + 2)): mb.boulder(kit, G, x, z, 2.2, ('stone', 'andesite', 'diorite'), 'rock', ore=(1, 3))
    place(QC[0], QC[1], '採石場', 'medium')
def quarry_ramps():
    for k_ in range(4):
        pass
# 採石場の小屋と機械
place_building(QC[0] + 34, QC[1] - 6, 10, 8, 3, P_WARE[1], floors=1, roof='gable', name='採石場の事務所', kind='office_shed', chests=2)

# ====================================================================== 山の展望台（北東の峰）
PK = (176, -176)
OB = place_building(PK[0] - 5, PK[1] - 5, 11, 11, 0, Pal(wall='minecraft:white_concrete', pillar='minecraft:light_gray_concrete', band='minecraft:light_gray_concrete', floor='minecraft:smooth_stone',
                    roof='minecraft:quartz_stairs', roof_full='minecraft:quartz_block', roof_slab='minecraft:quartz_slab', door='iron', light='minecraft:sea_lantern'),
                    floors=1, fh=5, roof='hip', name='山の展望台', kind='observatory', interior='lab', chests=2, rich=True, edge=6)
if OB: place(PK[0], PK[1], '山の展望台', 'small')

# ====================================================================== 川辺の公園（南）
RP = (-14, 116)
if kit.reserve(RP[0] - 10, RP[1] - 5, RP[0] + 10, RP[1] + 5, 'park', '川辺の公園', 'area', 0, 6):
    for x in range(RP[0] - 10, RP[0] + 11):
        for z in range(RP[1] - 5, RP[1] + 6):
            if not WATER[x + OFF, z + OFF] and 'grass' in cv.get(x, G.h(x, z), z): cv.put(x, G.h(x, z), z, 'minecraft:grass_block')
    place(RP[0], RP[1], '川辺の公園', 'small')
place_building(-40, 128, 9, 7, 0, P_HOUSE[2], floors=1, roof='gable', name='釣り小屋', kind='hut', chests=1, edge=6)
place_building(30, 88, 9, 8, 1, P_HOUSE[4], floors=1, roof='gable', name='ボート小屋', kind='boathouse', chests=1, edge=6)

# ====================================================================== 小さな探索地点（街道ぞい・野山）
SMALL = [((-104, -60), 'バス停'), ((96, 40), 'バス停'), ((-100, 60), 'コンビニ'), ((96, -40), 'ドライブイン'), ((-70, 150), 'キャンプ場'), ((60, 150), '牧場'),
         ((-60, -150), '物置'), ((70, -140), '山小屋'), ((-190, 70), '小屋'), ((186, 60), '小屋'), ((-30, 175), '見張り台'), ((120, 170), '見張り台'), ((-80, -175), '見張り台'),
         ((40, -120), '廃屋'), ((-110, -84), '信号所'), ((150, -120), '山小屋'), ((100, 175), '果樹園')]
for (x, z), name in SMALL:
    ok = False
    for dx, dz in ((0, 0), (8, 0), (-8, 0), (0, 8), (0, -8), (12, 12), (-12, -12), (12, -12), (-12, 12)):
        xx, zz = x + dx, z + dz
        if name == '見張り台':
            if kit.free(xx - 3, zz - 3, xx + 4, zz + 4, 2, 10): lookout(xx, zz, 9); ok = True; break
            continue
        p = P_HOUSE[(abs(xx) + abs(zz)) % len(P_HOUSE)] if name not in ('コンビニ', 'ドライブイン', 'バス停', '信号所') else P_OFFICE[(abs(xx)) % 4]
        w, d = (9, 7) if name != 'ドライブイン' else (13, 9)
        if name == 'バス停':
            if kit.reserve(xx - 3, zz - 1, xx + 3, zz + 1, 'bus_stop', name, 'cover', 1, 8):
                y = G.h(xx, zz)
                for a in range(-3, 4): kit.put(xx + a, y + 1, zz - 1, 'minecraft:glass_pane'); kit.put(xx + a, y + 3, zz, 'minecraft:smooth_stone_slab'); kit.put(xx + a, y + 3, zz - 1, 'minecraft:smooth_stone_slab')
                for a in (-3, 3): kit.col(xx + a, zz - 1, y + 1, y + 2, 'minecraft:iron_block')
                for a in range(-2, 3): kit.put(xx + a, y + 2, zz - 1, 'minecraft:glass_pane'); kit.windows.append((xx + a, y + 1, zz - 1, 'x')); kit.windows.append((xx + a, y + 2, zz - 1, 'x'))
                kit.chest(xx, y + 1, zz, 'south'); ok = True; break
            continue
        f = place_building(xx, zz, w, d, int(rng.integers(0, 4)), p, floors=1, roof='gable' if name not in ('コンビニ', 'ドライブイン', '信号所') else 'flat', name=name, kind='small_' + name, chests=1 + (name == 'ドライブイン'), edge=10)
        if f: ok = True; break
    if ok: kit.poi(x, z, name, 'small'); PLACES.append((x, z, name))

# ====================================================================== 追加の地点（空いた所をなくす）
# 3本目の住宅の通り（南西の西側）
span_road([(-190, 140), (-140, 140)], 3, 1)
print('houses SW3', house_row(140, 2, range(-186, -140, 15), seed=11))
# 南の牧場（川の南）
def paddock(x1, z1, x2, z2, gate):
    if not kit.reserve(x1, z1, x2, z2, 'paddock', '放牧場', 'area', 0, 8): return False
    def yf(x, z):
        y = G.h(x, z)
        return None if kit.locked(x, y + 1, z) else y + 1
    kit.fence_line([(x1, z1), (x2, z1), (x2, z2), (x1, z2), (x1, z1)], yf, 'minecraft:oak_fence', gate_at={gate})
    return True
place_building(-38, 166, 15, 11, 0, P_FARM, floors=1, fh=6, roof='gable', name='牧場の納屋', kind='barn', interior='hall', chests=2)
place_building(-12, 168, 10, 8, 1, P_HOUSE[0], floors=2, roof='gable', name='牧場の家', kind='farmhouse', chests=1)
paddock(-62, 160, -44, 186, (-44, 172)); paddock(4, 160, 26, 184, (4, 170))
for (x, z) in ((-56, 166), (-50, 180), (14, 166), (20, 178)): mb.hay(kit, G, x, z)
place(-25, 175, '南の牧場', 'medium')
# 南の集落（南東の丘）：礼拝堂と家
P_CHAPEL = Pal(wall='minecraft:stone_bricks', pillar='minecraft:polished_andesite', band='minecraft:polished_andesite', floor='minecraft:spruce_planks', roof='minecraft:deepslate_tile_stairs',
               roof_full='minecraft:deepslate_tiles', roof_slab='minecraft:deepslate_tile_slab', door='spruce', glass='minecraft:light_blue_stained_glass_pane', light='minecraft:lantern[hanging=true]')
place_building(92, 160, 9, 15, 0, P_CHAPEL, floors=1, fh=7, roof='gable', name='礼拝堂', kind='chapel', interior='hall', chests=2, rich=True)
for i, (x, z) in enumerate(((60, 160), (60, 178), (110, 178), (128, 160), (128, 178))):
    place_building(x, z, *HOUSE_PLANS[(i * 3) % 8][:2], i % 4, P_HOUSE[(i * 3 + 1) % 8], floors=HOUSE_PLANS[(i * 3) % 8][2], roof=HOUSE_PLANS[(i * 3) % 8][3] if HOUSE_PLANS[(i * 3) % 8][3] != 'terrace' else 'gable', name='家', kind='house', chests=1)
place(96, 172, '南の集落', 'medium')
# 高原の別荘地（北）
for i, (x, z) in enumerate(((52, -190), (74, -178), (52, -160), (78, -150))):
    place_building(x, z, 12, 10, i % 4, P_HOUSE[(i * 2 + 4) % 8], floors=2, roof=['terrace', 'hip', 'gable', 'terrace'][i], roof_access=True, name='別荘', kind='villa', chests=2, edge=6)
place(66, -170, '高原の別荘地', 'small')
# 丘の上の礼拝堂と墓地（北西寄り）
place_building(-66, -176, 9, 13, 0, P_CHAPEL, floors=1, fh=6, roof='gable', name='丘の礼拝堂', kind='chapel', interior='hall', chests=2)
for i in range(5): mb.low_wall(kit, G, -86 + (i % 3) * 6, -150 + (i // 3) * 6, 4, 'x', 'minecraft:mossy_stone_bricks', 'minecraft:mossy_stone_brick_slab', 'grave')
place(-66, -165, '丘の礼拝堂', 'small')
# 変電所（南東の角）
if kit.reserve(150, 160, 176, 182, 'substation', '変電所', 'building', 1, 8):
    y = site_y(150, 160, 176, 182); level_site(kit, G, 150, 160, 176, 182, y, top='minecraft:gravel', margin=3)
    def yf(x, z): return y + 1
    kit.fence_line([(150, 160), (176, 160), (176, 182), (150, 182), (150, 160)], yf, 'minecraft:iron_bars', h=2, gate_at=set())
    kit.put(163, y + 1, 182, 'minecraft:air'); kit.put(163, y + 2, 182, 'minecraft:air'); kit.put(162, y + 1, 182, 'minecraft:air'); kit.put(162, y + 2, 182, 'minecraft:air')
    for gx in range(154, 174, 6):
        for gz in range(164, 180, 6):
            kit.box(gx, y + 1, gz, gx + 2, y + 3, gz + 1, 'minecraft:light_gray_concrete'); kit.put(gx + 1, y + 4, gz, 'minecraft:lightning_rod'); kit.post(gx + 1, y + 4, gz)
            kit.covers['transformer'] += 1
    kit.chest(160, y + 1, 170, 'north'); kit.chest(169, y + 1, 176, 'west')
    place(163, 171, '変電所', 'small')
# 市街地の空き地を舗装（芝生と街路樹の植え込みを残す）
for x in range(-62, 63):
    for z in range(-56, 59):
        if kit.claimed[x + OFF, z + OFF] or ROADMASK[x + OFF, z + OFF]: continue
        b = cv.get(x, 4, z)
        if 'grass' in b or 'dirt' in b:
            cv.put(x, 4, z, 'minecraft:smooth_stone' if (x + z) % 2 else 'minecraft:polished_andesite')
            if not kit.locked(x, 5, z) and cv.get(x, 5, z) != 'minecraft:air' and passable(cv.get(x, 5, z)): cv.put(x, 5, z, 'minecraft:air')
# 屋上の設備（平屋根）と、店の看板・ひさし
for st in kit.sites:
    pass
# 家の裏庭の柵（家の後ろに2マス、他の敷地・道に重ならない所だけ）
def back_yard(f, w, d):
    pts_l = [(0, -1), (0, -3), (w - 1, -3), (w - 1, -1)]
    cells = []
    for (a, b), (c, e) in zip(pts_l, pts_l[1:]):
        for (lx, lz) in ck.line4((a, b), (c, e)): cells.append(f.xz(lx, lz))
    for (x, z) in cells:
        if not cv.inb(x, z) or ROADMASK[x + OFF, z + OFF] or WMASK[x + OFF, z + OFF]: return
        y = G.h(x, z)
        if kit.locked(x, y + 1, z) or abs(y - f.y0) > 1 or not passable(cv.get(x, y + 1, z)): return
        for st in kit.sites:
            x1, z1, x2, z2 = st['bbox']
            if x1 <= x <= x2 and z1 <= z <= z2 and st['bbox'] != (f.bbox()[0] - 1, f.bbox()[1] - 1, f.bbox()[2] + 1, f.bbox()[3] + 1): return
    gate = cells[len(cells) // 2]
    for (x, z) in cells:
        y = G.h(x, z)
        if (x, z) == gate: kit.put(x, y + 1, z, 'minecraft:oak_fence_gate[facing=north,open=false,in_wall=false,powered=false]')
        else: kit.put(x, y + 1, z, 'minecraft:oak_fence')
    # 庭の花壇
    for lx in range(1, w - 1, 3):
        x, z = f.xz(lx, -2); y = G.h(x, z)
        if cv.get(x, y + 1, z) == 'minecraft:air': kit.put(x, y + 1, z, ['minecraft:rose_bush[half=lower]', 'minecraft:peony[half=lower]', 'minecraft:azalea'][lx % 3] if lx % 3 == 2 else 'minecraft:azalea')
        if 'rose_bush' in cv.get(x, y + 1, z) or 'peony' in cv.get(x, y + 1, z): kit.put(x, y + 2, z, cv.get(x, y + 1, z).replace('lower', 'upper'))
for f, w, d in HOUSES: back_yard(f, w, d)

# ====================================================================== 遮蔽物（野外）：岩・倒木・木箱・車・低い壁
def scatter(fn, n, area, tries=4000):
    c = 0; t = 0
    while c < n and t < tries:
        t += 1; x, z = int(rng.integers(-PLAY_HALF + 10, PLAY_HALF - 10)), int(rng.integers(-PLAY_HALF + 10, PLAY_HALF - 10))
        if not area(x, z) or WMASK[x + OFF, z + OFF]: continue
        if fn(x, z): c += 1
    return c
open_land = lambda x, z: not (-75 <= x <= 75 and -66 <= z <= 66) and G.h(x, z) < 30
scatter(lambda x, z: mb.boulder(kit, G, x, z, 1.6 + rng.random() * 1.6, kind='rock', ore=(1 if rng.random() < .5 else 3, 2) if rng.random() < 0.35 else None), 140, open_land)
scatter(lambda x, z: mb.fallen_log(kit, G, x, z, int(rng.integers(4, 8)), ['x', 'z'][int(rng.integers(0, 2))], ['minecraft:oak_log', 'minecraft:birch_log', 'minecraft:spruce_log'][int(rng.integers(0, 3))]), 70, open_land)
scatter(lambda x, z: mb.crates(kit, G, x, z), 60, lambda x, z: open_land(x, z) and not forest[x + OFF, z + OFF])
scatter(lambda x, z: mb.low_wall(kit, G, x, z, int(rng.integers(4, 8)), ['x', 'z'][int(rng.integers(0, 2))], 'minecraft:cobblestone', 'minecraft:cobblestone_slab', 'stone_wall'), 50, open_land)
scatter(lambda x, z: mb.car(kit, G, x, z, ['x', 'z'][int(rng.integers(0, 2))], ['red', 'blue', 'white', 'black', 'gray'][int(rng.integers(0, 5))]), 40, lambda x, z: ROADMASK[x + OFF, z + OFF] is not None and any(ROADMASK[x + OFF + dx, z + OFF + dz] for dx in (-3, 3) for dz in (-3, 3) if 0 <= x + OFF + dx < N and 0 <= z + OFF + dz < N) and open_land(x, z))
scatter(lambda x, z: mb.hay(kit, G, x, z), 25, lambda x, z: -195 < x < -100 and -60 < z < 50)
# 街の中の遮蔽物（歩道の端の植え込み・資材・自販機）
for x in range(-70, 71, 11):
    for z in (-64, -4, 4, 58, 66):
        if rng.random() < 0.5: mb.crates(kit, G, x, z, 3, 'minecraft:barrel[facing=up]', 'street_crates')
# 木（街路樹・野山）
for t in range(2600):
    x, z = int(rng.integers(-PLAY_HALF + 6, PLAY_HALF - 5)), int(rng.integers(-PLAY_HALF + 6, PLAY_HALF - 5))
    if WMASK[x + OFF, z + OFF] or (-75 <= x <= 75 and -66 <= z <= 66) or forest[x + OFF, z + OFF]: continue
    if G.h(x, z) > 30 or rng.random() < 0.55: continue
    mb.tree(kit, G, x, z, ['oak', 'birch', 'oak', 'spruce' if G.h(x, z) > 12 else 'oak', 'dark', 'cherry' if rng.random() < 0.15 else 'birch'][int(rng.integers(0, 6))])
# 草花
for t in range(9000):
    x, z = int(rng.integers(-HALF, HALF + 1)), int(rng.integers(-HALF, HALF + 1))
    y = G.h(x, z)
    if cv.get(x, y, z) == 'minecraft:grass_block' and cv.get(x, y + 1, z) == 'minecraft:air' and not kit.claimed[x + OFF, z + OFF]:
        cv.put(x, y + 1, z, 'minecraft:short_grass' if rng.random() < 0.8 else ['minecraft:poppy', 'minecraft:dandelion', 'minecraft:cornflower', 'minecraft:oxeye_daisy'][int(rng.integers(0, 4))])

# ====================================================================== チェスト（足りない分は野外の物陰に）
WANT = 165
CHEST_SEP = [18]   # 1.9.307：野外のチェストどうしの間隔（『チェストが多い』地点のまわりでは半分）
def ground_chest(x, z):
    y = G.h(x, z)
    if kit.claimed[x - 1 + OFF:x + 2 + OFF, z - 1 + OFF:z + 2 + OFF].any() or WMASK[x + OFF, z + OFF] or y > 32: return False
    if any(abs(x - c[0]) + abs(z - c[2]) < CHEST_SEP[0] for c in cv.chests + cv.riches): return False
    if not cv.get(x, y, z).startswith('minecraft:grass') and 'dirt' not in cv.get(x, y, z) and 'podzol' not in cv.get(x, y, z): return False
    cv.put(x, y + 1, z, 'minecraft:air')
    if not kit.chest(x, y + 1, z, ['north', 'south', 'east', 'west'][int(rng.integers(0, 4))]): return False
    kit.claimed[x - 1 + OFF:x + 2 + OFF, z - 1 + OFF:z + 2 + OFF] = True
    # 物陰：チェストの後ろ（前の反対側）に樽
    face = [k_ for k_ in ('north', 'south', 'east', 'west') if f'facing={k_}' in cv.get(x, y + 1, z)][0]
    bx_, bz_ = {'north': (0, 1), 'south': (0, -1), 'east': (-1, 0), 'west': (1, 0)}[face]
    if cv.get(x + bx_, y + 1, z + bz_) == 'minecraft:air' and not any('chest' in cv.get(x + bx_ + a, y + 1, z + bz_ + b) for a in (-1, 0, 1) for b in (-1, 0, 1) if (a, b) != (-bx_, -bz_)):
        kit.put(x + bx_, y + 1, z + bz_, 'minecraft:barrel[facing=up]')
    return True
# 1.9.307：大きな地点の役割（鉱石が多い・チェストが多い）。チェストが多い地点のまわりに先に置く
kit.roles = mb.landmark_roles(kit)
mb.bias_chests(kit, kit.roles, ground_chest, CHEST_SEP)
t = 0
while len(cv.chests) + len(cv.riches) < WANT and t < 20000:
    t += 1; x, z = int(rng.integers(-185, 186)), int(rng.integers(-185, 186))
    ground_chest(x, z)
# 特別チェスト（金色の粒）：大きな地点の目立つ所。足りなければ既存のチェストを格上げ
mb.pick_riches(kit, kit.roles, 12)   # 1.9.307：9→12。チェストが多い地点の近くから優先

# ====================================================================== 鉱石（山の岩肌・岩・採石場）
mb.ore_veins(kit, G, 160, lambda x, z: MTN[x + OFF, z + OFF] > 8 or (abs(x - QC[0]) < 30 and abs(z - QC[1]) < 24) or True, kit.roles, kinds=(1, 3))   # 1.9.307：鉱脈（かたまり）で、鉱石が多い地点に偏らせる

# ====================================================================== 開始地点（建物と地形のあとで決める）
cands = mb.spawn_candidates(kit, G, lambda x, z: G.h(x, z) < 26 and not WMASK[x + OFF, z + OFF], step=5)
cands = [c for c in cands if mb.near_chest(cv, c, 40)]   # 1.9.307：近くにチェストがある候補から選ぶ（選んだあとで落とすと20か所に届かない）
sp = kit.pick_spawns(cands, n=20, min_sep=34, center_avoid=55)
sp = [p for p in sp if mb.near_chest(cv, p, 40)]
cv.spawns = sp
print('spawn candidates', len(cands), 'chosen', len(sp))

mb.export(ROOT, 'br', 'oa:br', '地上', cv, kit, PLACES, HEAD, Y0, TOP, SEED, f"{ROOT}/data/oa/function/map/internal/tiles", 'oa:map/internal/tiles',
          supply_skip=('バス停', '見張り台', '物置', '小屋'), png=PNG, t0=T0, framework=True,
          check_kw=dict(spawns_min=16, border_continuous=True, start=(0, -45)))
