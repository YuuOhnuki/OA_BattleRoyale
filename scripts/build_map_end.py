#!/usr/bin/env python3
"""OA Battle Royale 1.9.306: エンドマップ「Fractured Dimension（裂けた次元）」（oa:br_end）。
使い方: py -3 scripts/build_map_end.py <repo root> [--png 真上.png] [--seed N]

ひと続きのエンドストーンの大地を、深い「次元の裂け目」が3本横切る。裂け目には橋・転移装置が架かり、
落ちても底の上昇気流（プラグインの oa.gim_up）とはしごで戻れる。中央に城や壁はない。
- 大きな地点：竜の祭壇（中央の広場と黒曜石の柱）・異星の都市・結晶の森・浮岩の採掘場・裂け目の研究所・虚空の神殿
- 中くらいの地点：観測ドーム・転送ステーション・コーラスの林・廃墟の居住区・発電塔・低重力の台地 など
- 小さな地点：見張り所・祠・物置など
仕掛け（プラグイン map/MapGimmickService）：oa.gim_up_<h>（裂け目の底）、oa.gim_tp_<dx>_<dy>_<dz>（裂け目の両側の転移装置）、
oa.gim_grav_<r>（低重力の台地）、oa.gim_warp（裂け目の近くの歪みの演出）。
塔の砲撃（プラグイン TowerBarrage）は post が書く oa:maps spikes.end（黒曜石の柱の頂上）を使う。
以前の maps/end/roll・layout は互換のため何もしない関数として残す。
"""
import sys, os, math, json, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mapkit as mk
import citykit as ck
import mapbase as mb
from mapkit import Canvas, HALF, N, OFF, passable, PLAY_HALF
from citykit import Kit, Frame, Pal, building, M
from mapbase import X, Z, smooth, poly_dist, flatten, Ground, level_site, road

T0 = time.time()
ROOT = sys.argv[1]
def arg(name, d=None): return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else d
SEED = int(arg('--seed', 20261209)); PNG = arg('--png')
HEAD = '# 生成: scripts/build_map_end.py（直接編集しない）'
rng = np.random.default_rng(SEED)
Y0, TOP = -36, 44
cv = Canvas(Y0, TOP)
kit = Kit(cv, rng, 'end')
PLACES = []
def place(x, z, name, size='small'):
    PLACES.append((x, z, name)); kit.poi(x, z, name, size)
GIMS = []
def gim(x, y, z, tags): GIMS.append((x, y, z, tags))

# ====================================================================== 地形
n1 = smooth(70, SEED + 1) * 2 - 1; n2 = smooth(22, SEED + 2) * 2 - 1
Hf = 1 + 4.0 * n1 + 1.5 * n2
# 台地（低重力の台地・浮岩の採掘場のそば）
for (cx, cz, r, h) in ((-130, 120, 30, 10), (140, -40, 26, 8), (-30, -150, 22, 7)):
    d = np.hypot(X - cx, Z - cz) / r
    Hf = np.where(d < 1, np.maximum(Hf, 1 + h * np.clip((1 - d) * 3, 0, 1)), Hf)
# 平らにする所
for (x1, z1, x2, z2, y) in ((-36, -36, 36, 36, 1), (-170, -170, -80, -80, 2), (80, 80, 170, 170, 1), (90, -170, 170, -100, 2), (-60, 120, 40, 180, 0)):
    Hf = flatten(Hf, x1, z1, x2, z2, y, 12)
RIFTS = [[(-206, -40), (-150, -55), (-100, -30), (-60, -70), (-40, -120), (-50, -206)],
         [(60, -206), (70, -140), (50, -80), (90, -50), (150, -60), (206, -30)],
         [(-206, 70), (-150, 60), (-90, 90), (-40, 70), (10, 110), (60, 100), (120, 140), (150, 206)]]
RD = [poly_dist(r) for r in RIFTS]
RIFT = np.zeros((N, N), bool); RIM = np.zeros((N, N), bool)
for d in RD:
    w = 4.5 + 1.2 * smooth(9, SEED + 7)
    RIFT |= d < w; RIM |= (d >= w) & (d < w + 3)
H = np.round(Hf).astype(int)
H = np.clip(H, -6, 16)
H[RIFT] = -30
rn = rng.random((N, N))
top = np.where(rn < 0.9, 'minecraft:end_stone', 'minecraft:end_stone_bricks').astype(object)
sub = np.full((N, N), 'minecraft:end_stone', object)
top[RIFT] = np.where(rn[RIFT] < 0.5, 'minecraft:obsidian', 'minecraft:crying_obsidian')
top[RIM] = np.where(rn[RIM] < 0.6, 'minecraft:end_stone', 'minecraft:obsidian')
G = Ground(cv, H, top, sub, stone='minecraft:end_stone', deep='minecraft:obsidian')
# 裂け目の壁の模様（紫の光）
for (x, z) in zip(*np.nonzero(RIFT)):
    x, z = int(x) - OFF, int(z) - OFF
    if rn[x + OFF, z + OFF] < 0.04: kit.put(x, -29, z, 'minecraft:amethyst_cluster[facing=up,waterlogged=false]')
kit.claimed[RIFT] = True

# ====================================================================== 材料
P_ALIEN = [Pal(found='minecraft:end_stone_bricks', floor='minecraft:purpur_block', wall='minecraft:white_concrete', pillar='minecraft:purpur_pillar', band='minecraft:magenta_glazed_terracotta' if False else 'minecraft:purpur_block',
               roof='minecraft:purpur_stairs', roof_full='minecraft:purpur_block', roof_slab='minecraft:purpur_slab', door='iron', glass='minecraft:magenta_stained_glass_pane',
               light='minecraft:end_rod', stair='minecraft:purpur_stairs', flat='minecraft:purpur_block', rail='minecraft:iron_bars', carpet='minecraft:magenta_carpet'),
           Pal(found='minecraft:end_stone_bricks', floor='minecraft:smooth_quartz', wall='minecraft:end_stone_bricks', pillar='minecraft:purpur_pillar', band='minecraft:purpur_block',
               roof='minecraft:end_stone_brick_stairs', roof_full='minecraft:end_stone_bricks', roof_slab='minecraft:end_stone_brick_slab', door='birch', glass='minecraft:purple_stained_glass_pane',
               light='minecraft:sea_lantern', stair='minecraft:end_stone_brick_stairs', flat='minecraft:end_stone_bricks', rail='minecraft:birch_fence', carpet='minecraft:purple_carpet'),
           Pal(found='minecraft:obsidian', floor='minecraft:polished_blackstone', wall='minecraft:black_concrete', pillar='minecraft:purpur_pillar', band='minecraft:crying_obsidian',
               roof='minecraft:polished_blackstone_stairs', roof_full='minecraft:polished_blackstone', roof_slab='minecraft:polished_blackstone_slab', door='iron', glass='minecraft:purple_stained_glass_pane',
               light='minecraft:end_rod', stair='minecraft:polished_blackstone_stairs', flat='minecraft:polished_blackstone', rail='minecraft:iron_bars', carpet='minecraft:black_carpet'),
           Pal(found='minecraft:end_stone_bricks', floor='minecraft:warped_planks', wall='minecraft:white_terracotta', pillar='minecraft:warped_stem', band='minecraft:cyan_terracotta',
               roof='minecraft:warped_stairs', roof_full='minecraft:warped_planks', roof_slab='minecraft:warped_slab', door='warped', glass='minecraft:cyan_stained_glass_pane',
               light='minecraft:sea_lantern', stair='minecraft:warped_stairs', flat='minecraft:warped_planks', rail='minecraft:warped_fence', carpet='minecraft:cyan_carpet')]

def site_y(x1, z1, x2, z2):
    hs = sorted(G.h(x, z) for x in range(x1, x2 + 1, 2) for z in range(z1, z2 + 1, 2))
    return hs[len(hs) // 2]
def dims(w, d, r): return (w, d) if r % 2 == 0 else (d, w)
def place_building(x0, z0, w, d, r, Pl, y=None, **kw):
    W, D = dims(w, d, r)
    if not kit.free(x0 - 1, z0 - 1, x0 + W, z0 + D, kw.get('margin', 1), kw.get('edge', 8)): return None
    if RIM[x0 - 3 + OFF:x0 + W + 3 + OFF, z0 - 3 + OFF:z0 + D + 3 + OFF].any(): return None
    yy = site_y(x0, z0, x0 + W - 1, z0 + D - 1) if y is None else y
    level_site(kit, G, x0 - 2, z0 - 2, x0 + W + 1, z0 + D + 1, yy, 'minecraft:end_stone', 'minecraft:end_stone_bricks', 3)
    return building(kit, x0, z0, w, d, r, yy, Pl, **kw)
def try_build(cx, cz, rad, w, d, Pl, tries=60, **kw):
    for t in range(tries):
        a = rng.random() * 2 * math.pi; rr = rad * math.sqrt(rng.random())
        x, z = int(cx + rr * math.cos(a)), int(cz + rr * math.sin(a))
        if not (-PLAY_HALF + 10 <= x <= PLAY_HALF - 10 - w and -PLAY_HALF + 10 <= z <= PLAY_HALF - 10 - d): continue
        f = place_building(x, z, w, d, int(rng.integers(0, 4)), Pl, **dict(kw))
        if f: return f
    return None
CHEST_BUDGET = [160]
def nch(k=1):
    c = max(0, min(k, CHEST_BUDGET[0])); CHEST_BUDGET[0] -= c; return c
ROADMASK = np.zeros((N, N), bool)
def street(pts, width=5, walk=1, lamps=14):
    return road(kit, G, pts, width, walk, asphalt='minecraft:end_stone_bricks', line='minecraft:purpur_block', side='minecraft:smooth_quartz',
                lamps=lamps, lamp_wall='minecraft:end_stone_brick_wall', mark=ROADMASK)

# ====================================================================== 黒曜石の柱（塔の砲撃の砲台）
SPIKES = []
def spike(x, z, r, h, force=False):
    R = int(math.ceil(r))
    if force: kit.claimed[x - R - 1 + OFF:x + R + 2 + OFF, z - R - 1 + OFF:z + R + 2 + OFF] = True   # 祭壇の広場の一部（敷地は広場のもの）
    elif not kit.reserve(x - R - 1, z - R - 1, x + R + 1, z + R + 1, 'spike', '黒曜石の柱', 'building', 1, 8): return False
    y = G.h(x, z)
    for dx in range(-R, R + 1):
        for dz in range(-R, R + 1):
            if math.hypot(dx, dz) <= r + 0.3:
                kit.col(x + dx, z + dz, G.h(x + dx, z + dz) - 2, y + h, 'minecraft:obsidian' if (dx + dz) % 5 else 'minecraft:crying_obsidian')
    kit.put(x, y + h + 1, z, 'minecraft:end_rod[facing=up]')
    SPIKES.append((x, y + h + 1, z))
    return True

# ====================================================================== 中央：竜の祭壇（広場・8本の柱・祭壇）
if kit.reserve(-30, -30, 30, 30, 'altar', '竜の祭壇', 'area', 0, 0):
    y = 1
    level_site(kit, G, -32, -32, 32, 32, y, 'minecraft:end_stone', 'minecraft:end_stone_bricks', 4)
    for dx in range(-30, 31):
        for dz in range(-30, 31):
            d = math.hypot(dx, dz)
            if d <= 30: cv.put(dx, y, dz, 'minecraft:end_stone_bricks' if int(d) % 5 else 'minecraft:purpur_block')
    for dx in range(-4, 5):   # 祭壇（低い段、上に竜の卵の飾り…ではなく紫の結晶）
        for dz in range(-4, 5):
            if max(abs(dx), abs(dz)) <= 4: kit.put(dx, y + 1, dz, 'minecraft:bedrock' if max(abs(dx), abs(dz)) == 4 else 'minecraft:end_stone_bricks')
    for (dx, dz) in ((0, 4), (0, -4), (4, 0), (-4, 0)):
        kit.put(dx, y + 1, dz, 'minecraft:end_stone_brick_stairs[facing=' + {(0, 4): 'north', (0, -4): 'south', (4, 0): 'west', (-4, 0): 'east'}[(dx, dz)] + ',half=bottom,shape=straight,waterlogged=false]')
    kit.put(0, y + 2, 0, 'minecraft:end_rod[facing=up]')
    if kit.chest(2, y + 2, 0, 'east', rich=True): nch()
    if kit.chest(-2, y + 2, 0, 'west', rich=True): nch()
    place(0, 0, '竜の祭壇', 'large')
for k in range(8):
    a = math.radians(22.5 + 45 * k); spike(int(round(24 * math.cos(a))), int(round(24 * math.sin(a))), 2.3 + (k % 3) * 0.6, (18, 26, 22, 30, 20, 28, 24, 32)[k], force=True)
# 1.9.308：祭壇の北に「OA」のロゴ（床と同じ高さ）とビーコン
mb.oa_logo_floor(kit, 0, -17, 1, back='minecraft:obsidian', rim='minecraft:purpur_block', beacon=True)
kit.claimed[np.hypot(X, Z) < 31] = True

# ====================================================================== 道（中央から各地点へ）
street([(30, 0), (80, 4), (124, 10)])
street([(-30, 0), (-80, -6), (-124, -14)])
street([(0, 30), (-4, 80), (-10, 150)])
street([(0, -30), (6, -80), (10, -124)])
for p in ((-110, -110), (110, 110), (130, -130), (-120, 130)):
    street([(int(p[0] * 0.25), int(p[1] * 0.25)), p], 3, 1)

# 道が裂け目を渡る所は、土の土手ではなく石のアーチ橋（下は空ける、両側に塀）
for (xi, zi) in zip(*np.nonzero(RIFT & ROADMASK)):
    x, z = int(xi) - OFF, int(zi) - OFF
    y = G.h(x, z)
    for yy in range(-29, y - 2):
        if not kit.locked(x, yy, z): cv.put(x, yy, z, 'minecraft:air')
    cv.put(x, y - 1, z, 'minecraft:end_stone_bricks'); cv.put(x, y - 2, z, 'minecraft:end_stone_brick_slab[type=top,waterlogged=false]')
    for (dx, dz) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        if RIFT[x + dx + OFF, z + dz + OFF] and not ROADMASK[x + dx + OFF, z + dz + OFF]:
            if not kit.locked(x, y + 1, z): cv.put(x, y + 1, z, 'minecraft:end_stone_brick_wall')
            break
    kit.claimed[xi, zi] = True
# ====================================================================== 異星の都市（北西）：白い塔・ドーム・低い棟
AC = (-124, -124)
def dome(cx, cz, r, name, kind='dome'):
    """ガラスのドーム（半球、4方向に入口、中に低い台とチェスト）。"""
    R = r + 1
    if not kit.reserve(cx - R, cz - R, cx + R, cz + R, kind, name, 'building', 1, 6): return False
    y = site_y(cx - r, cz - r, cx + r, cz + r)
    level_site(kit, G, cx - R, cz - R, cx + R, cz + R, y, 'minecraft:end_stone', 'minecraft:end_stone_bricks', 2)
    for dx in range(-R, R + 1):
        for dz in range(-R, R + 1):
            for dy in range(0, r + 1):
                d = math.sqrt(dx * dx + dz * dz + dy * dy)
                if r - 0.5 <= d < r + 0.5: kit.put(cx + dx, y + 1 + dy, cz + dz, 'minecraft:purple_stained_glass' if dy > 1 else 'minecraft:end_stone_bricks')
                elif d < r - 0.5: kit.put(cx + dx, y + 1 + dy, cz + dz, 'minecraft:air')
            if math.hypot(dx, dz) < r + 0.5: cv.put(cx + dx, y, cz + dz, 'minecraft:purpur_block')
    for (ux, uz) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        for k in range(r - 2, r + 2):
            for o in (-1, 0, 1):
                xx, zz = cx + ux * k + (o if uz else 0), cz + uz * k + (o if ux else 0)
                kit.col(xx, zz, y + 1, y + 3, 'minecraft:air'); cv.put(xx, y, zz, 'minecraft:purpur_block')
        kit.clear_need(cx + ux * (r + 1), y + 1, cz + uz * (r + 1))
    kit.put(cx, y + 1, cz, 'minecraft:end_stone_bricks'); kit.put(cx, y + 2, cz, 'minecraft:end_rod[facing=up]')
    kit.put(cx, y + r, cz, 'minecraft:sea_lantern')
    if CHEST_BUDGET[0] > 0 and kit.chest(cx + 2, y + 1, cz + 2, 'north'): nch()
    if r >= 9 and CHEST_BUDGET[0] > 0 and kit.chest(cx - 3, y + 1, cz - 2, 'south'): nch()
    return True
dome(AC[0], AC[1], 11, '大ドーム', 'dome_big')
for i in range(12):
    w, d, fl, rf = [(11, 9, 4, 'terrace'), (9, 9, 5, 'terrace'), (13, 10, 2, 'flat'), (12, 9, 3, 'terrace'), (10, 8, 2, 'flat'), (9, 9, 4, 'terrace')][i % 6]
    try_build(AC[0], AC[1], 52, w, d, P_ALIEN[i % len(P_ALIEN)], floors=fl, fh=4, roof=rf, roof_access=(rf == 'terrace'), name=['白い塔', '研究棟', '住居棟', '管理塔', '倉庫', '尖塔'][i % 6],
              kind='alien_tower', interior=['office', 'lab', 'house', 'office', 'factory', 'none'][i % 6], chests=nch(1))
for (dx, dz) in ((40, 6), (6, 40), (-30, 34)): dome(AC[0] + dx, AC[1] + dz, 6, '小ドーム', 'dome')
place(AC[0], AC[1], '異星の都市', 'large')

# ====================================================================== 結晶の森（北東）
CC = (126, -138)
for t in range(600):
    x, z = int(CC[0] + rng.integers(-52, 53)), int(CC[1] + rng.integers(-48, 49))
    if not cv.inb(x, z) or kit.claimed[x - 2 + OFF:x + 3 + OFF, z - 2 + OFF:z + 3 + OFF].any() or RIM[x + OFF, z + OFF]: continue
    if not mb._fp(kit, x - 1, z - 1, x + 1, z + 1, 'crystal', 1): continue
    y = G.h(x, z); h = int(rng.integers(4, 12)); lean = (int(rng.integers(-1, 2)), int(rng.integers(-1, 2)))
    for k in range(h):
        ox, oz = (lean[0] * k) // 4, (lean[1] * k) // 4
        m = 'minecraft:amethyst_block' if k < h - 2 else 'minecraft:purple_stained_glass'
        kit.put(x + ox, y + 1 + k, z + oz, m)
        if k < h // 2: kit.put(x + ox + 1, y + 1 + k, z + oz, m)
        if k < h // 3: kit.put(x + ox, y + 1 + k, z + oz + 1, m)
    kit.put(x + (lean[0] * h) // 4, y + 1 + h, z + (lean[1] * h) // 4, 'minecraft:amethyst_cluster[facing=up,waterlogged=false]')
for i in range(4): try_build(CC[0], CC[1], 40, 9, 8, P_ALIEN[1], floors=1 + i % 2, fh=4, roof='flat', name='結晶の観測所', kind='crystal_lab', interior='lab', chests=nch(1))
place(CC[0], CC[1], '結晶の森', 'large')

# ====================================================================== 浮岩の採掘場（南西の台地）：頭上の浮岩（はしごで上る）と坑夫の小屋
FC = (-130, 120)
for i in range(5): try_build(FC[0], FC[1], 34, [10, 9, 11][i % 3], 8, P_ALIEN[2], floors=1 + i % 2, fh=4, roof=['flat', 'gable', 'hip'][i % 3], name=['採掘基地', '坑夫の小屋', '精製所'][i % 3], kind='rock_mine', interior=['factory', 'house', 'factory'][i % 3], chests=nch(1))
nfl = 0
for t in range(200):
    if nfl >= 4: break
    x, z = int(FC[0] + rng.integers(-30, 31)), int(FC[1] + rng.integers(-30, 31))
    if kit.claimed[x - 5 + OFF:x + 6 + OFF, z - 5 + OFF:z + 6 + OFF].any(): continue
    y = G.h(x, z); fy = y + 9
    if not kit.reserve(x - 5, z - 5, x + 5, z + 5, 'floating_rock', '浮岩', 'building', 1, 8): continue
    for dx in range(-4, 5):
        for dz in range(-4, 5):
            d = math.hypot(dx, dz)
            if d <= 4.3:
                dep = int(1 + 3 * (1 - d / 4.4))
                for k in range(dep): kit.put(x + dx, fy - k, z + dz, 'minecraft:end_stone' if k else ('minecraft:end_stone_bricks' if d < 3 else 'minecraft:end_stone'))
    for yy in range(y + 1, fy - 3 + 1):
        pass
    # はしご：岩の南の端の下から上へ（岩の縁の外側に柱、はしごはその北面）
    lx, lz = x, z + 5
    kit.col(lx, lz + 1, y + 1, fy, 'minecraft:end_stone_bricks')
    for yy in range(G.h(lx, lz) + 1, fy + 2): kit.put(lx, yy, lz, 'minecraft:ladder[facing=north,waterlogged=false]')
    kit.put(lx, fy, lz, 'minecraft:ladder[facing=north,waterlogged=false]')
    kit.col(lx, lz - 1, fy - 3, fy, 'minecraft:end_stone_bricks')   # はしごの上の端から岩へ
    kit.put(lx, fy + 1, lz - 1, 'minecraft:air')
    if CHEST_BUDGET[0] > 0 and kit.chest(x - 1, fy + 1, z, 'east'): nch()
    gim(x + 2, fy + 1, z, ['oa.gim', 'oa.gim_warp'])
    nfl += 1
gim(FC[0], G.h(FC[0], FC[1]) + 1, FC[1], ['oa.gim', 'oa.gim_grav', 'oa.gim_grav_28'])
place(FC[0], FC[1], '浮岩の採掘場', 'large')

# ====================================================================== 裂け目の研究所（南東）
LC = (122, 122)
try_build(LC[0], LC[1], 10, 18, 13, P_ALIEN[0], floors=3, fh=4, roof='terrace', roof_access=True, name='裂け目の研究所', kind='rift_lab', interior='lab', chests=nch(2), rich=True)
for i in range(5): try_build(LC[0], LC[1], 40, [10, 11, 9][i % 3], [8, 9, 8][i % 3], P_ALIEN[(i + 1) % 4], floors=1 + i % 2, fh=4, roof=['flat', 'terrace', 'flat'][i % 3], name=['観測棟', '資材庫', '宿舎'][i % 3], kind='lab_annex', interior=['lab', 'factory', 'house'][i % 3], chests=nch(1))
place(LC[0], LC[1], '裂け目の研究所', 'large')

# ====================================================================== 虚空の神殿（南）
TC = (-10, 150)
TEM = try_build(TC[0], TC[1], 8, 21, 15, P_ALIEN[2], floors=2, fh=6, roof='flat', name='虚空の神殿', kind='void_temple', interior='hall', chests=nch(2), rich=True)
for i in range(4): spike(TC[0] + [-26, 26, -26, 26][i], TC[1] + [-18, -18, 20, 20][i], 1.6, 14 + i * 2)
for i in range(3): try_build(TC[0], TC[1], 34, 9, 8, P_ALIEN[1], floors=1, fh=5, roof='hip', name='神官の家', kind='priest', interior='house', chests=nch(1))
place(TC[0], TC[1], '虚空の神殿', 'large')

# ====================================================================== 中くらいの地点
MEDS = [((150, -40), '低重力の台地', 'grav'), ((-150, 30), '観測ドーム', 'dome'), ((40, -160), '転送ステーション', 'tp'), ((-60, 40), 'コーラスの林', 'chorus'),
        ((70, 60), '廃墟の居住区', 'ruins'), ((-170, -40), '発電塔', 'tower'), ((150, 40), '黒曜石の広場', 'spikes'), ((-30, -150), '紫の台地', 'grav2')]
for (x, z), name, kind in MEDS:
    if kind == 'grav':
        gim(x, G.h(x, z) + 1, z, ['oa.gim', 'oa.gim_grav', 'oa.gim_grav_24'])
        try_build(x, z, 16, 10, 8, P_ALIEN[3], floors=2, fh=4, roof='flat', name='重力研究所', kind='grav_lab', interior='lab', chests=nch(1))
    elif kind == 'grav2':
        gim(x, G.h(x, z) + 1, z, ['oa.gim', 'oa.gim_grav', 'oa.gim_grav_18'])
        try_build(x, z, 14, 9, 8, P_ALIEN[0], floors=1, fh=5, roof='flat', name='紫の小屋', kind='purple_hut', interior='house', chests=nch(1))
    elif kind == 'dome':
        for t in range(40):
            if dome(x + int(rng.integers(-10, 11)), z + int(rng.integers(-10, 11)), 8, name): break
    elif kind == 'tp':
        try_build(x, z, 12, 13, 10, P_ALIEN[0], floors=2, fh=4, roof='flat', name='転送ステーション', kind='tp_station', interior='office', chests=nch(2))
    elif kind == 'chorus':
        for t in range(160):
            xx, zz = x + int(rng.integers(-22, 23)), z + int(rng.integers(-22, 23))
            if kit.claimed[xx - 1 + OFF:xx + 2 + OFF, zz - 1 + OFF:zz + 2 + OFF].any() or RIM[xx + OFF, zz + OFF]: continue
            y = G.h(xx, zz); h = int(rng.integers(3, 7))
            if 'end_stone' not in cv.get(xx, y, zz): continue
            kit.col(xx, zz, y + 1, y + h, 'minecraft:chorus_plant[down=true,up=true,north=false,south=false,east=false,west=false]')
            kit.put(xx, y + h, zz, 'minecraft:chorus_flower[age=5]'); kit.put(xx, y + 1, zz, 'minecraft:chorus_plant[down=true,up=true,north=false,south=false,east=false,west=false]')
            kit.claimed[xx + OFF, zz + OFF] = True; kit.covers['chorus'] += 1
        try_build(x, z, 18, 8, 7, P_ALIEN[3], floors=1, fh=4, roof='hip', name='林の小屋', kind='chorus_hut', interior='house', chests=nch(1))
    elif kind == 'ruins':
        for i in range(4): try_build(x, z, 22, [9, 10, 8, 11][i], [8, 8, 7, 9][i], P_ALIEN[(i + 2) % 4], floors=1 + i % 2, fh=4, roof='flat', name='廃墟の住居', kind='ruin_house', interior='house', chests=nch(1))
    elif kind == 'tower':
        try_build(x, z, 10, 9, 9, P_ALIEN[2], floors=5, fh=4, roof='terrace', roof_access=True, name='発電塔', kind='power_tower', interior='none', chests=nch(2))
    elif kind == 'spikes':
        for i in range(3): spike(x + [-10, 10, 0][i], z + [-6, -6, 10][i], 1.8, 16 + i * 4)
        try_build(x, z, 20, 9, 8, P_ALIEN[2], floors=1, fh=5, roof='flat', name='番人の小屋', kind='guard_hut', interior='hall', chests=nch(1))
    place(x, z, name, 'medium')

# ====================================================================== 裂け目：橋・転移装置・上昇気流・はしご・歪み
TOPE = lambda x, z: G.h(x, z) if cv.inb(x, z) and not RIFT[x + OFF, z + OFF] else None
kit.claimed[RIFT] = False
nb = 0
for k, pts in enumerate(RIFTS):
    L = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]
    side = None
    for si, ((ax, az), (bx, bz)) in enumerate(zip(pts, pts[1:])):
        for t_ in (0.5,):
            mx, mz = ax + (bx - ax) * t_, az + (bz - az) * t_
            if not (-PLAY_HALF + 16 < mx < PLAY_HALF - 16 and -PLAY_HALF + 16 < mz < PLAY_HALF - 16): continue
            ll = math.hypot(bx - ax, bz - az); nx, nz = -(bz - az) / ll, (bx - ax) / ll
            ca = (int(round(mx - nx * 14)), int(round(mz - nz * 14))); cb = (int(round(mx + nx * 14)), int(round(mz + nz * 14)))
            # 裂け目の両側の陸（線の左右）
            sgn = (X - ax) * (bz - az) - (Z - az) * (bx - ax)
            near_ = (RD[k] < 24) & ~RIFT
            A = near_ & (sgn > 0); Bm = near_ & (sgn < 0)
            if not A[ca[0] + OFF, ca[1] + OFF]: A, Bm = Bm, A
            r_ = ck.bridge_between(kit, A, Bm, ca, cb, TOPE, 3, ['end', 'iron', 'deep'][(k + si) % 3], max_slope=0.34)
            if r_ and not r_.get('bad'): nb += 1
            elif si % 2 == 1:
                # 橋が架からない所は転移装置（両側の台。マーカーの上に乗ると向こう側へ）
                pa = ca; pb = cb
                if TOPE(*pa) is not None and TOPE(*pb) is not None and not kit.claimed[pa[0] + OFF, pa[1] + OFF] and not kit.claimed[pb[0] + OFF, pb[1] + OFF]:
                    ya, yb = TOPE(*pa), TOPE(*pb)
                    for (p, q, yp, yq) in ((pa, pb, ya, yb), (pb, pa, yb, ya)):
                        kit.put(p[0], yp, p[1], 'minecraft:crying_obsidian')
                        for (dx, dz) in ((1, 0), (-1, 0), (0, 1), (0, -1)): kit.put(p[0] + dx, yp, p[1] + dz, 'minecraft:purpur_block')
                        kit.claimed[p[0] - 1 + OFF:p[0] + 2 + OFF, p[1] - 1 + OFF:p[1] + 2 + OFF] = True
                        gim(p[0], yp + 1, p[1], ['oa.gim', 'oa.gim_tp', f'oa.gim_tp_{q[0] - p[0]}_{yq - yp}_{q[1] - p[1]}'])
                    kit.covers['tp_pad'] += 2
kit.claimed[RIFT] = True
print('rift bridges', nb)
# 底の上昇気流と、壁のはしご
ups = 0
for (x, z) in zip(*np.nonzero(RIFT)):
    x, z = int(x) - OFF, int(z) - OFF
    if (x * 13 + z * 7) % 211 == 0 and all(RIFT[x + a + OFF, z + b + OFF] for a in (-1, 0, 1) for b in (-1, 0, 1)):
        if any(abs(x - g[0]) + abs(z - g[2]) < 30 for g in GIMS if 'oa.gim_up' in ' '.join(g[3])): continue
        kit.put(x, -30, z, 'minecraft:end_gateway' if False else 'minecraft:crying_obsidian')
        gim(x, -29, z, ['oa.gim', 'oa.gim_up', 'oa.gim_up_36'])
        ups += 1
lad = 0
for (x, z) in zip(*np.nonzero(RIFT)):
    x, z = int(x) - OFF, int(z) - OFF
    if (x * 7 + z * 3) % 37: continue
    for (dx, dz, face) in ((1, 0, 'west'), (-1, 0, 'east'), (0, 1, 'north'), (0, -1, 'south')):
        if cv.inb(x + dx, z + dz) and not RIFT[x + dx + OFF, z + dz + OFF]:
            yt = G.h(x + dx, z + dz)
            for yy in range(-29, yt + 1): kit.put(x, yy, z, f'minecraft:ladder[facing={face},waterlogged=false]')
            lad += 1; break
for k, pts in enumerate(RIFTS):
    for (ax, az), (bx, bz) in zip(pts, pts[1:]):
        mx, mz = int((ax + bx) / 2), int((az + bz) / 2)
        if cv.inb(mx, mz): gim(mx, -20, mz, ['oa.gim', 'oa.gim_warp'])
print('updrafts', ups, 'ladders', lad)

# ====================================================================== 小さな地点
SMALLS = ['見張り所', '祠', '物置', '休憩所', '中継所', '見張り所', '補給所', '小さな祭壇', '観測台', '倉庫', '番小屋', '避難所', '見張り所', '祠', '物置', '中継所', '研究小屋', '旗の丘']
ns = 0
for i, name in enumerate(SMALLS):
    for t in range(300):
        x, z = int(rng.integers(-180, 181)), int(rng.integers(-180, 181))
        if any(math.hypot(x - p[0], z - p[1]) < 30 for p in PLACES): continue
        if '見張り' in name: f = place_building(x, z, 9, 9, i % 4, P_ALIEN[2], floors=3, fh=4, roof='terrace', roof_access=True, name=name, kind='watchtower', interior='none', chests=nch(1), edge=10)
        elif name in ('祠', '小さな祭壇'):
            f = None
            if kit.reserve(x - 2, z - 2, x + 2, z + 2, 'shrine', name, 'cover', 1, 10) and not RIM[x - 3 + OFF:x + 4 + OFF, z - 3 + OFF:z + 4 + OFF].any():
                y = site_y(x - 2, z - 2, x + 2, z + 2); level_site(kit, G, x - 2, z - 2, x + 2, z + 2, y, 'minecraft:end_stone', 'minecraft:purpur_block', 2)
                for (a, b) in ((-2, -2), (2, -2), (-2, 2), (2, 2)):
                    kit.col(x + a, z + b, y + 1, y + 3, 'minecraft:purpur_pillar')
                for a in range(-2, 3):
                    for b in range(-2, 3): kit.put(x + a, y + 4, z + b, 'minecraft:purpur_slab')
                kit.put(x, y + 1, z - 1, 'minecraft:end_stone_bricks'); kit.put(x, y + 2, z - 1, 'minecraft:end_rod[facing=up]')
                if CHEST_BUDGET[0] > 0 and kit.chest(x, y + 1, z + 1, 'south'): nch()
                f = True
        else: f = place_building(x, z, [8, 9, 7][i % 3], 7, i % 4, P_ALIEN[i % 4], floors=1, fh=4, roof=['flat', 'hip', 'gable'][i % 3], name=name, kind='outpost', interior=['house', 'factory', 'hall'][i % 3], chests=nch(1), edge=10)
        if f: place(x, z, name, 'small'); ns += 1; break
print('smalls', ns)

# ====================================================================== 遮蔽物
def scatter(fn, n, area, tries=9000):
    c = 0; t = 0
    while c < n and t < tries:
        t += 1; x, z = int(rng.integers(-PLAY_HALF + 8, PLAY_HALF - 8)), int(rng.integers(-PLAY_HALF + 8, PLAY_HALF - 8))
        if RIFT[x + OFF, z + OFF] or RIM[x + OFF, z + OFF] or not area(x, z): continue
        if fn(x, z): c += 1
    return c
ANY = lambda x, z: True
scatter(lambda x, z: mb.boulder(kit, G, x, z, 1.4 + rng.random() * 1.6, ('end_stone', 'end_stone', 'obsidian', 'end_stone_bricks'), 'rock', ore=((1 if rng.random() < .5 else 3), 2) if rng.random() < 0.3 else None), 300, ANY)
scatter(lambda x, z: mb.low_wall(kit, G, x, z, int(rng.integers(3, 7)), ['x', 'z'][int(rng.integers(0, 2))], 'minecraft:end_stone_bricks', 'minecraft:end_stone_brick_slab', 'low_wall'), 160, ANY)
scatter(lambda x, z: mb.low_wall(kit, G, x, z, int(rng.integers(3, 6)), ['x', 'z'][int(rng.integers(0, 2))], 'minecraft:purpur_block', 'minecraft:purpur_slab', 'ruin_wall'), 100, ANY)
scatter(lambda x, z: mb.crates(kit, G, x, z, None, 'minecraft:barrel[facing=up,open=false]', 'crates'), 100, ANY)
def pillar(x, z):
    if not mb._fp(kit, x, z, x + 1, z + 1, 'obsidian_pillar', 1): return False
    y = G.h(x, z); h = int(rng.integers(3, 7))
    for (a, b) in ((0, 0), (1, 0), (0, 1), (1, 1)):
        if (a, b) == (0, 0) or rng.random() < 0.75: kit.col(x + a, z + b, G.h(x + a, z + b) + 1, y + h - int(rng.integers(0, 2)), 'minecraft:obsidian')
    return True
scatter(pillar, 160, ANY)
def crystal_small(x, z):
    if not mb._fp(kit, x, z, x, z, 'crystal_small', 1): return False
    y = G.h(x, z); h = int(rng.integers(2, 4))
    kit.col(x, z, y + 1, y + h, 'minecraft:amethyst_block'); kit.put(x, y + h + 1, z, 'minecraft:amethyst_cluster[facing=up,waterlogged=false]')
    return True
scatter(crystal_small, 120, ANY)
for t in range(1200):
    x, z = int(rng.integers(-195, 196)), int(rng.integers(-195, 196))
    if kit.claimed[x + OFF, z + OFF] or RIFT[x + OFF, z + OFF]: continue
    y = G.h(x, z)
    if cv.get(x, y + 1, z) == 'minecraft:air' and 'end_stone' in cv.get(x, y, z) and rng.random() < 0.4:
        kit.put(x, y + 1, z, 'minecraft:chorus_flower[age=5]') if rng.random() < 0.3 else None

# ====================================================================== チェスト・鉱石・開始地点
CHEST_SEP = [18]   # 1.9.307：野外のチェストどうしの間隔（『チェストが多い』地点のまわりでは半分）
def ground_chest(x, z):
    y = G.h(x, z)
    if kit.claimed[x - 1 + OFF:x + 2 + OFF, z - 1 + OFF:z + 2 + OFF].any() or RIFT[x + OFF, z + OFF] or RIM[x + OFF, z + OFF]: return False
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
mb.ore_veins(kit, G, 160, lambda x, z: not RIFT[x + OFF, z + OFF], kit.roles, kinds=(1, 3))   # 1.9.307：鉱脈（かたまり）で、鉱石が多い地点に偏らせる
cands = mb.spawn_candidates(kit, G, lambda x, z: not RIFT[x + OFF, z + OFF] and not RIM[x + OFF, z + OFF], step=5)
cands = [c for c in cands if mb.near_chest(cv, c, 40)]   # 1.9.307：近くにチェストがある候補から選ぶ（選んだあとで落とすと20か所に届かない）
sp = kit.pick_spawns(cands, n=20, min_sep=34, center_avoid=45)
cv.spawns = [p for p in sp if mb.near_chest(cv, p, 40)]
print('spawn candidates', len(cands), 'chosen', len(cv.spawns))

def extra(n, r):
    x1, z1, x2, z2 = r
    box_ = f"dx={x2 - x1},dy={TOP - Y0},dz={z2 - z1}"
    L = [f"execute positioned ~{x1} ~{Y0} ~{z1} run kill @e[type=minecraft:marker,tag=oa.gim,{box_}]",
         f"execute positioned ~{x1} ~{Y0} ~{z1} run kill @e[type=minecraft:block_display,tag=oa.mdeco,{box_}]",
         f"execute positioned ~{x1} ~{Y0} ~{z1} run kill @e[type=minecraft:block_display,tag=oa.isle,{box_}]"]
    for (x, y, z, tags) in GIMS:
        if mk.inrect(r, x, z):
            L.append(f"execute positioned ~{x} ~{y} ~{z} align xyz positioned ~0.5 ~0 ~0.5 run summon minecraft:marker ~ ~ ~ {{Tags:[{','.join(json.dumps(t) for t in tags)}]}}")
    return L
rep = mb.export(ROOT, 'end', 'oa:br_end', 'エンド', cv, kit, PLACES, HEAD, Y0, TOP, SEED, f"{ROOT}/data/oa/function/maps/end/tiles", 'oa:maps/end/tiles',
                supply_skip=('見張り所',), png=PNG, t0=T0, extra=extra, check_kw=dict(spawns_min=16, border_continuous=True, start=(0, 10)))
D = f"{ROOT}/data/oa/function/maps/end"
post = open(f"{D}/post.mcfunction", encoding='utf-8').read().rstrip('\n').split('\n')
post = post[:-1] + ["data modify storage oa:maps spikes.end set value [" + ",".join(f"{{x:{x},y:{y + 80},z:{z}}}" for x, y, z in SPIKES) + "]"] + post[-1:]
open(f"{D}/post.mcfunction", 'w', encoding='utf-8').write('\n'.join(post) + '\n')
open(f"{D}/roll.mcfunction", 'w', encoding='utf-8').write(f"{HEAD}。1.9.306 からエンドは固定の配置で、抽選はしない（map/internal/job/begin からの呼び出しの互換のため残す）\n")
open(f"{D}/layout.mcfunction", 'w', encoding='utf-8').write(f"{HEAD}。1.9.306 から使わない（互換のため残す。地点名と柱の位置は post が登録する）\n")
print('spikes', len(SPIKES), 'gims', len(GIMS))
