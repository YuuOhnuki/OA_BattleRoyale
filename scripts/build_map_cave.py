#!/usr/bin/env python3
"""OA Battle Royale 1.9.306: 地下マップ「Deep Civilization（地底文明）」（oa:br_cave）。
使い方: py -3 scripts/build_map_cave.py <repo root> [--png 真上.png] [--seed N]

広い空洞と太いトンネルでつないだ地下の世界。y は会場の原点（絶対 80）からの相対で -40〜0（絶対 40〜80）。
y=0 はバリア（天井の上へ抜けない）、-40 は岩盤。床はおおむね -30（絶対 50）。途中参加の配置（spawn_cave_try）は絶対 45〜78 の床を探す。
- 中央：地底の大広場（8本の石柱・市場の屋台・ランプの輪。終盤演出の立ち位置は床の中心＝絶対 y51）
- 北西：地底都市（下の街と、12マス上の段の上の街。階段・はしごの昇降路でつなぐ）
- 北東：紫水晶の晶洞（研究所）／東：廃坑（坑道の下の段・トロッコの線路・坑夫の小屋）
- 南東：地底湖（湖の上の橋・島の遺跡・舟小屋）／南西：古代遺跡（深層岩の遺跡とスカルク）
- 南：繁茂した洞窟（キノコ農場の村）／西：鍾乳洞（地熱発電所）／北：地底鉄道の駅
- まわりのトンネルの途中に、小さな部屋（野営地・倉庫・祠など）
明るさ：空洞の天井に光る石を等間隔で埋め、トンネルはランタン（暗すぎて進めない所を作らない）。
"""
import sys, os, math, json, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mapkit as mk
import citykit as ck
import mapbase as mb
from mapkit import Canvas, HALF, N, OFF, passable, PLAY_HALF
from citykit import Kit, Frame, Pal, building, M
from mapbase import X, Z, smooth, poly_dist, level_site

T0 = time.time()
ROOT = sys.argv[1]
def arg(name, d=None): return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else d
SEED = int(arg('--seed', 20261207)); PNG = arg('--png')
HEAD = '# 生成: scripts/build_map_cave.py（直接編集しない）'
rng = np.random.default_rng(SEED)
Y0, TOP = -40, 0
cv = Canvas(Y0, TOP)
kit = Kit(cv, rng, 'cave')
PLACES = []
def place(x, z, name, size='small'):
    PLACES.append((x, z, name)); kit.poi(x, z, name, size)

# ====================================================================== 空洞とトンネル（床 FL・天井 CE：天井は最初の固体の y）
OPEN = np.zeros((N, N), bool); FL = np.full((N, N), -30, int); CE = np.full((N, N), -30, int)
AREA = np.zeros((N, N), int)   # 0 = トンネル・小部屋
TERR = np.zeros((N, N), bool)  # 都市の上の段
nE = smooth(10, SEED + 5); nF = smooth(16, SEED + 6)
AREAS = {}
def cavern(aid, name, cx, cz, rx, rz, floor, height, noise=0.12):
    d = np.hypot((X - cx) / rx, (Z - cz) / rz) * (1 + noise * (nE * 2 - 1))
    m = d < 1
    fl = floor + np.round((nF - 0.5) * 2).astype(int)
    ce = fl + 4 + np.round((height - 4) * np.sqrt(np.clip(1 - d ** 6, 0, 1))).astype(int)
    FL[m] = fl[m]; CE[m] = np.maximum(np.where(OPEN[m], CE[m], -99), ce[m]); OPEN[m] = True; AREA[m] = aid
    AREAS[aid] = dict(name=name, c=(cx, cz), rx=rx, rz=rz, floor=floor, mask=m)
    return m

def poly_param(pts):
    """折れ線までの距離と、線に沿った位置（0〜1）。"""
    L = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts, pts[1:])]; tot = sum(L)
    dist = np.full(X.shape, 1e9); tt = np.zeros(X.shape); acc = 0
    for (a, b), l in zip(zip(pts, pts[1:]), L):
        vx, vz = b[0] - a[0], b[1] - a[1]; ll = vx * vx + vz * vz or 1
        t = np.clip(((X - a[0]) * vx + (Z - a[1]) * vz) / ll, 0, 1)
        dd = np.hypot(X - (a[0] + t * vx), Z - (a[1] + t * vz))
        better = dd < dist
        dist = np.where(better, dd, dist); tt = np.where(better, (acc + t * l) / tot, tt); acc += l
    return dist, tt

TUN = []
def tunnel(pts, fa, fb, width=9, height=7):
    dist, t = poly_param(pts)
    hw = width / 2
    m = dist < hw * (1 + 0.15 * (nE * 2 - 1))
    s = t * t * (3 - 2 * t)
    fl = np.round(fa + (fb - fa) * s).astype(int)
    ce = fl + 3 + np.round((height - 3) * np.sqrt(np.clip(1 - (dist / hw) ** 2, 0, 1))).astype(int)
    new = m & ~OPEN
    FL[new] = fl[new]; CE[new] = ce[new]
    both = m & OPEN
    CE[both] = np.maximum(CE[both], np.minimum(ce[both], FL[both] + height))
    OPEN[m] = True
    TUN.append((pts, width))
    return m

cavern(1, '地底の大広場', 0, 0, 36, 36, -30, 20, 0.05)
cavern(2, '地底都市', -112, -108, 78, 62, -30, 27, 0.08)
cavern(3, '紫水晶の晶洞', 118, -118, 52, 48, -27, 19)
cavern(4, '廃坑', 145, 30, 44, 62, -28, 14)
cavern(5, '地底湖', 98, 136, 72, 52, -30, 22)
cavern(6, '古代遺跡', -118, 118, 68, 62, -31, 22)
cavern(7, '繁茂した洞窟', 4, 160, 40, 34, -28, 16)
cavern(8, '鍾乳洞', -160, 16, 36, 46, -28, 20)
cavern(9, '地底鉄道の駅', 6, -152, 50, 28, -28, 15)
# 都市の上の段（北側）
CITY = AREAS[2]
TERR = CITY['mask'] & (Z < CITY['c'][1] - 26)
FL[TERR] = -18; CE[TERR] = np.maximum(CE[TERR], -3)
# 中央の床は平ら（終盤演出のランプ・立ち位置）
cm = AREAS[1]['mask']; FL[cm] = -30
d0 = np.hypot(X, Z); CE[cm] = np.where(d0[cm] < 26, -10, CE[cm])
# トンネル（外周の輪と、中央への道）
OUTER = [(9, (6, -152)), (3, (118, -118)), (4, (145, 30)), (5, (98, 136)), (7, (4, 160)), (6, (-118, 118)), (8, (-160, 16)), (2, (-112, -108))]
FLOOR = {k: AREAS[k]['floor'] for k in AREAS}
for i in range(len(OUTER)):
    (a, pa), (b, pb) = OUTER[i], OUTER[(i + 1) % len(OUTER)]
    mx, mz = (pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2
    # 外へふくらませる（中央の広場から離す）
    r = math.hypot(mx, mz) or 1; push = 18
    mid = (mx + mx / r * push + rng.integers(-8, 9), mz + mz / r * push + rng.integers(-8, 9))
    tunnel([pa, mid, pb], FLOOR[a], FLOOR[b], 9, 7)
for (k, p) in OUTER[::2] + [OUTER[3], OUTER[5]]:
    mid = (p[0] * 0.5 + rng.integers(-10, 11), p[1] * 0.5 + rng.integers(-10, 11))
    tunnel([(0, 0), mid, p], -30, FLOOR[k], 9, 7)
# 小さな部屋（トンネルの途中の横に）
ROOMS = []
for i in range(26):
    for t_ in range(200):
        x, z = int(rng.integers(-180, 181)), int(rng.integers(-180, 181))
        if not OPEN[x + OFF, z + OFF] or AREA[x + OFF, z + OFF] != 0: continue
        ang = rng.random() * 2 * math.pi; cx_, cz_ = int(x + 13 * math.cos(ang)), int(z + 13 * math.sin(ang))
        if not (-182 < cx_ < 182 and -182 < cz_ < 182): continue
        if any(math.hypot(cx_ - a, cz_ - b) < 30 for a, b, _ in ROOMS): continue
        if (AREA[cx_ - 18 + OFF:cx_ + 19 + OFF, cz_ - 18 + OFF:cz_ + 19 + OFF] > 0).any(): continue
        f0 = int(FL[x + OFF, z + OFF])
        rr = 9 + int(rng.integers(0, 4))
        dd = np.hypot(X - cx_, Z - cz_)
        m = (dd < rr) & ~OPEN
        FL[m] = f0; CE[m] = f0 + 4 + np.round(5 * np.sqrt(np.clip(1 - (dd[m] / rr) ** 4, 0, 1))).astype(int); OPEN[m] = True
        tunnel([(x, z), (cx_, cz_)], f0, f0, 5, 5)
        ROOMS.append((cx_, cz_, f0)); break
rmz = np.random.default_rng(SEED + 309)   # 洞窟の網は専用の乱数（建物などの抽選の並びを変えない）
# 1.9.309：入り組んだ洞窟の網。ランダムな2点を、曲がりくねった細いトンネル（幅4〜7）で結ぶ。行き止まりの枝も出す
def open_point(rng_, area0=True):
    for _ in range(400):
        x, z = int(rng_.integers(-178, 179)), int(rng_.integers(-178, 179))
        if OPEN[x + OFF, z + OFF] and (not area0 or AREA[x + OFF, z + OFF] == 0) and not TERR[x + OFF, z + OFF]: return x, z
    return None
def wiggle(a, b, n, amp):
    pts = [a]
    for k in range(1, n):
        t = k / n; vx, vz = b[0] - a[0], b[1] - a[1]; L = math.hypot(vx, vz) or 1
        off = amp * (rmz.random() * 2 - 1)
        pts.append((a[0] + vx * t - vz / L * off, a[1] + vz * t + vx / L * off))
    pts.append(b); return [(max(-182, min(182, x)), max(-182, min(182, z))) for x, z in pts]
NMAZE = 0
for i in range(46):
    a = open_point(rmz, area0=(i % 3 != 0))
    if a is None: continue
    ang = rmz.random() * 2 * math.pi; L = 45 + rmz.random() * 90
    b0 = (a[0] + L * math.cos(ang), a[1] + L * math.sin(ang))
    if max(abs(b0[0]), abs(b0[1])) > 176: continue
    fa = int(FL[a[0] + OFF, a[1] + OFF]); bx, bz = int(b0[0]), int(b0[1])
    fb = int(FL[bx + OFF, bz + OFF]) if OPEN[bx + OFF, bz + OFF] else fa + int(rmz.integers(-3, 4))
    w = int(rmz.integers(4, 8)); tunnel(wiggle(a, (bx, bz), int(L // 12) + 2, 10 + L * 0.12), fa, fb, w, max(5, w))
    NMAZE += 1
    if rmz.random() < 0.7:   # 枝（行き止まりの小部屋に続くこともある）
        t_ = rmz.random(); mx, mz = a[0] + (bx - a[0]) * t_, a[1] + (bz - a[1]) * t_
        ang2 = ang + (1 if rmz.random() < 0.5 else -1) * (0.8 + rmz.random() * 0.9); L2 = 14 + rmz.random() * 26
        c2 = (mx + L2 * math.cos(ang2), mz + L2 * math.sin(ang2))
        if max(abs(c2[0]), abs(c2[1])) < 176:
            f2 = int(round(fa + (fb - fa) * t_)); tunnel(wiggle((mx, mz), c2, 3, 6), f2, f2, 4, 5); NMAZE += 1
print('maze tunnels', NMAZE)
# 都市の段の縁より内側を、床の段差 ±1 にならす（段の崖は残す）
for it in range(6):
    F = FL.copy()
    for (dx, dz) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        nb = np.roll(np.roll(FL, dx, 0), dz, 1); ob = np.roll(np.roll(OPEN, dx, 0), dz, 1); tb = np.roll(np.roll(TERR, dx, 0), dz, 1)
        ok = OPEN & ob & (TERR == tb)
        F = np.where(ok & (F > nb + 1), nb + 1, F)
    FL = F
CE = np.where(OPEN, np.clip(np.maximum(CE, FL + 4), None, -3), CE)
FL = np.clip(FL, Y0 + 3, -10)
# 外周の端（生成範囲の外側 4 マス）は岩のまま
edge = (np.abs(X) > PLAY_HALF - 6) | (np.abs(Z) > PLAY_HALF - 6)
OPEN &= ~edge

# ====================================================================== ボクセル
AREA_FLOOR = {0: ('minecraft:stone', 'minecraft:andesite', 'minecraft:gravel'), 1: ('minecraft:polished_deepslate', 'minecraft:deepslate_tiles'),
              2: ('minecraft:stone_bricks', 'minecraft:polished_andesite'), 3: ('minecraft:calcite', 'minecraft:smooth_basalt'),
              4: ('minecraft:gravel', 'minecraft:coarse_dirt', 'minecraft:stone'), 5: ('minecraft:stone', 'minecraft:clay', 'minecraft:gravel'),
              6: ('minecraft:deepslate', 'minecraft:sculk', 'minecraft:cobbled_deepslate'), 7: ('minecraft:moss_block', 'minecraft:rooted_dirt', 'minecraft:moss_block'),
              8: ('minecraft:dripstone_block', 'minecraft:tuff', 'minecraft:stone'), 9: ('minecraft:polished_andesite', 'minecraft:stone')}
AREA_WALL = {0: 'minecraft:stone', 1: 'minecraft:deepslate', 2: 'minecraft:stone', 3: 'minecraft:calcite', 4: 'minecraft:stone', 5: 'minecraft:stone',
             6: 'minecraft:deepslate', 7: 'minecraft:moss_block', 8: 'minecraft:dripstone_block', 9: 'minecraft:stone'}
STONE = cv.P('minecraft:stone'); DEEP = cv.P('minecraft:deepslate'); AIR = 0
yy = np.arange(Y0, TOP + 1)
cv.g[:, :, :] = np.where(yy[None, None, :] < -26, DEEP, STONE).astype(np.uint16)
cv.g[:, :, 0] = cv.P('minecraft:bedrock')
# 空洞のまわり（2マス以内）の壁の材料
near = np.zeros((N, N), int)
from scipy import ndimage as ndi
dist_in, (ix, iz) = ndi.distance_transform_edt(~OPEN, return_indices=True)
nearA = AREA[ix, iz]
shell = (dist_in > 0) & (dist_in <= 3)
rn = rng.random((N, N))
for aid, mat in AREA_WALL.items():
    m = shell & (nearA == aid)
    if not m.any() or mat == 'minecraft:stone': continue
    v = cv.P(mat)
    xs, zs = np.nonzero(m)
    cv.g[xs, zs, 4:] = np.where(cv.g[xs, zs, 4:] != 0, v, 0)
for (x, z) in zip(*np.nonzero(OPEN)):
    f, c, a = int(FL[x, z]), int(CE[x, z]), int(AREA[x, z])
    cv.g[x, z, f + 1 - Y0:c - Y0] = AIR
    mats = AREA_FLOOR[a]; cv.g[x, z, f - Y0] = cv.P(mats[int(rn[x, z] * len(mats)) % len(mats)] if rn[x, z] < 0.85 else mats[0])
    wm = AREA_WALL[a]
    if wm != 'minecraft:stone': cv.g[x, z, c - Y0] = cv.P(wm)
    cv.g[x, z, f - 1 - Y0] = cv.P(wm if a else 'minecraft:stone')
# 地底湖の水（湖の中は床を下げる）
LAKE = AREAS[5]['mask'].copy()
lc = AREAS[5]['c']; ld = np.hypot((X - lc[0]) / 52, (Z - lc[1]) / 36)
WATERM = LAKE & (ld < 1)
WL = -31
for (x, z) in zip(*np.nonzero(WATERM)):
    depth = int(round(1 + 5 * (1 - ld[x, z])))
    f = WL - depth
    FL[x, z] = f
    cv.g[x, z, WL + 1 - Y0:int(CE[x, z]) - Y0] = AIR
    cv.g[x, z, f + 1 - Y0:WL + 1 - Y0] = cv.P('minecraft:water')
    cv.g[x, z, f - Y0] = cv.P('minecraft:clay' if rn[x, z] < 0.5 else 'minecraft:gravel')
    cv.g[x, z, f - 1 - Y0] = STONE
# 湖の岸は水面＋1（上がりやすく）
shore = LAKE & ~WATERM & (ld < 1.25)
FL[shore] = WL + 1
for (x, z) in zip(*np.nonzero(shore)):
    cv.g[x, z, WL + 2 - Y0:int(CE[x, z]) - Y0] = AIR; cv.g[x, z, WL + 1 - Y0] = cv.P('minecraft:gravel' if rn[x, z] < 0.5 else 'minecraft:stone')
# 湖の島（遺跡を置く）
ISLE = (np.hypot(X - (lc[0] + 8), Z - (lc[1] + 2)) < 11)
for (x, z) in zip(*np.nonzero(ISLE)):
    FL[x, z] = WL + 1; cv.g[x, z, Y0 + 1 - Y0:WL + 2 - Y0] = STONE; cv.g[x, z, WL + 1 - Y0] = cv.P('minecraft:moss_block')
    cv.g[x, z, WL + 2 - Y0:int(CE[x, z]) - Y0] = AIR
WATERM &= ~ISLE
# 1.9.311：水から上がれるように、水際2マスの床は水面と同じ高さ（床の上面＝水面）、その外の1マスは水面+1
dw = ndi.distance_transform_edt(~WATERM)
NSHORE = 0
for ring, top_ in ((((dw > 0) & (dw <= 2.0)), WL), (((dw > 2.0) & (dw <= 3.0)), WL + 1)):
    for (x, z) in zip(*np.nonzero(ring & OPEN & (FL > top_))):
        f0 = int(FL[x, z]); mat = cv.g[x, z, f0 - Y0]
        cv.g[x, z, top_ + 1 - Y0:int(CE[x, z]) - Y0] = AIR; cv.g[x, z, top_ - Y0] = mat; FL[x, z] = top_; NSHORE += 1
print('lake shore lowered', NSHORE)

rwm = np.random.default_rng(SEED + 310)
# 1.9.309：立体の洞窟（ワーム）。トンネルの床の2点を結び、途中で上か下へ最大10ブロックうねって、ほかのトンネルの上・下を通る。
# 掘るのは自然の岩だけ（岩盤・水・建物の材料は掘らない）。空洞の床（床とその下3マス）は残す。湖のまわりは掘らない。
ROCKS = {cv.P(b) for b in ('minecraft:stone', 'minecraft:deepslate', 'minecraft:calcite', 'minecraft:moss_block', 'minecraft:dripstone_block', 'minecraft:tuff',
                          'minecraft:andesite', 'minecraft:gravel', 'minecraft:smooth_basalt', 'minecraft:coarse_dirt', 'minecraft:clay', 'minecraft:rooted_dirt', 'minecraft:cobbled_deepslate')}
ROCKA = np.zeros(len(cv.pal) + 64, bool)
for v in ROCKS: ROCKA[v] = True
NOLAKE = ndi.binary_dilation(WATERM | LAKE, iterations=4)
GLOW = [cv.P('minecraft:glowstone'), cv.P('minecraft:shroomlight'), cv.P('minecraft:ochre_froglight')]
SPH = {}
def sphere(r):
    if r not in SPH:
        R = int(math.ceil(r)); SPH[r] = [(dx, dy, dz) for dx in range(-R, R + 1) for dy in range(-R, R + 1) for dz in range(-R, R + 1) if dx * dx + dy * dy * 1.3 + dz * dz <= r * r]
    return SPH[r]
WORM = np.zeros((N, N), bool)
CARVED = np.zeros(cv.g.shape, bool)   # 1.9.311：ワームが掘ったマス（出られない区間を埋め戻す）
def worm(a, b, ya, yb, r, bump):
    L = math.hypot(b[0] - a[0], b[1] - a[1]); n = int(L)
    if n < 20: return 0
    bump = max(-0.38 * L / math.pi, min(0.38 * L / math.pi, bump))
    hx, hz = a; carved = 0; ph = rwm.random() * 6.3
    RV = int(r / math.sqrt(1.3))
    for k in range(n + 1):
        t = k / n
        # 目的地へ向かいながら左右にうねる
        tx, tz = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        side = 7 * math.sin(t * math.pi * 2.2 + ph) * math.sin(t * math.pi)
        vx, vz = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        cx, cz = tx - vz * side, tz + vx * side
        cy = ya + (yb - ya) * t + bump * math.sin(math.pi * t) + r - 1
        ix, iy, iz = int(round(cx)), int(round(cy)), int(round(cz))
        for dx, dy, dz in sphere(r):
            x, y, z = ix + dx, iy + dy, iz + dz
            if not (-PLAY_HALF + 7 < x < PLAY_HALF - 7 and -PLAY_HALF + 7 < z < PLAY_HALF - 7) or not (Y0 + 2 <= y <= -4): continue
            xo, zo = x + OFF, z + OFF
            if NOLAKE[xo, zo]: continue
            # 空洞の床の下をくぐるときは床（床とその下3マス）を残す。管の底が床に近い所（両端）は床までつなげる（1.9.311。以前は端も床の下で止まり、3段上がれずに出られなかった）
            if OPEN[xo, zo] and FL[xo, zo] - 3 <= y <= FL[xo, zo] and iy - RV < FL[xo, zo] - 2: continue
            v = cv.g[xo, zo, y - Y0]
            if not ROCKA[v]: continue
            cv.g[xo, zo, y - Y0] = AIR; carved += 1; WORM[xo, zo] = True; CARVED[xo, zo, y - Y0] = True
        if k % 9 == 4:   # 明かり：天井に光るブロックを埋める
            yc = iy + int(math.ceil(r)) + 1
            if Y0 + 2 <= yc <= -4 and ROCKA[cv.g[ix + OFF, iz + OFF, yc - Y0]] and cv.g[ix + OFF, iz + OFF, yc - 1 - Y0] == AIR:
                cv.g[ix + OFF, iz + OFF, yc - Y0] = GLOW[k % 3]
    return carved
NW = 0; CARV = 0
for i in range(70):
    a = open_point(rwm, area0=(i % 4 != 0))
    if a is None: continue
    ang = rwm.random() * 2 * math.pi; L = 40 + rwm.random() * 80
    b = (int(a[0] + L * math.cos(ang)), int(a[1] + L * math.sin(ang)))
    if max(abs(b[0]), abs(b[1])) > 176: continue
    if not OPEN[b[0] + OFF, b[1] + OFF]:   # 終点は空洞の中に寄せる（両端がつながる）
        q = open_point(rwm)
        if q is None or math.hypot(q[0] - a[0], q[1] - a[1]) < 30: continue
        b = q
    ya = int(FL[a[0] + OFF, a[1] + OFF]) + 1; yb = int(FL[b[0] + OFF, b[1] + OFF]) + 1
    bump = (1 if rwm.random() < 0.45 else -1) * (5 + rwm.random() * 6)
    c = worm(a, b, ya, yb, 1.9 + rwm.random() * 1.0, bump)
    if c: NW += 1; CARV += c
print('worms', NW, 'carved', CARV)

class CaveG:
    def __init__(self): self.cv = cv; self.H = FL
    def h(self, x, z):
        x = max(-HALF, min(HALF, int(x))); z = max(-HALF, min(HALF, int(z)))
        return int(self.H[x + OFF, z + OFF])
G = CaveG()
kit.claimed[~OPEN] = True
kit.claimed[WATERM] = True

def headroom(x1, z1, x2, z2, need):
    """足場の範囲がすべて空洞で、天井まで need 以上あるか。"""
    x1, x2 = sorted((x1, x2)); z1, z2 = sorted((z1, z2))
    if not (-HALF <= x1 and x2 <= HALF and -HALF <= z1 and z2 <= HALF): return False
    sl = (slice(x1 + OFF, x2 + OFF + 1), slice(z1 + OFF, z2 + OFF + 1))
    if not OPEN[sl].all() or WATERM[sl].any(): return False
    f = FL[sl]; return int((CE[sl] - f.max()).min()) >= need and int(f.max() - f.min()) <= 3

# ====================================================================== 材料
P_CITY = [Pal(found='minecraft:stone_bricks', floor='minecraft:spruce_planks', wall='minecraft:stone_bricks', pillar='minecraft:polished_andesite', band='minecraft:chiseled_stone_bricks',
              roof='minecraft:deepslate_tile_stairs', roof_full='minecraft:deepslate_tiles', roof_slab='minecraft:deepslate_tile_slab', door='spruce', glass='minecraft:glass_pane',
              light='minecraft:lantern[hanging=true]', stair='minecraft:spruce_stairs', flat='minecraft:polished_andesite', rail='minecraft:spruce_fence'),
          Pal(found='minecraft:cobbled_deepslate', floor='minecraft:dark_oak_planks', wall='minecraft:deepslate_bricks', pillar='minecraft:polished_deepslate', band='minecraft:chiseled_deepslate',
              roof='minecraft:cobbled_deepslate_stairs', roof_full='minecraft:cobbled_deepslate', roof_slab='minecraft:cobbled_deepslate_slab', door='dark_oak', glass='minecraft:yellow_stained_glass_pane',
              light='minecraft:lantern[hanging=true]', stair='minecraft:dark_oak_stairs', flat='minecraft:polished_deepslate', rail='minecraft:dark_oak_fence'),
          Pal(found='minecraft:tuff', floor='minecraft:oak_planks', wall='minecraft:tuff_bricks', pillar='minecraft:polished_tuff', band='minecraft:chiseled_tuff',
              roof='minecraft:tuff_brick_stairs', roof_full='minecraft:tuff_bricks', roof_slab='minecraft:tuff_brick_slab', door='oak', glass='minecraft:glass_pane',
              light='minecraft:lantern[hanging=true]', stair='minecraft:oak_stairs', flat='minecraft:polished_tuff', rail='minecraft:oak_fence'),
          Pal(found='minecraft:stone', floor='minecraft:birch_planks', wall='minecraft:mud_bricks', pillar='minecraft:stripped_spruce_log', band='minecraft:stripped_spruce_log',
              roof='minecraft:spruce_stairs', roof_full='minecraft:spruce_planks', roof_slab='minecraft:spruce_slab', door='birch', glass='minecraft:glass_pane',
              light='minecraft:lantern[hanging=true]', stair='minecraft:birch_stairs', flat='minecraft:packed_mud', rail='minecraft:birch_fence'),
          Pal(found='minecraft:stone', floor='minecraft:spruce_planks', wall='minecraft:polished_granite', pillar='minecraft:stripped_dark_oak_log', band='minecraft:stripped_dark_oak_log',
              roof='minecraft:brick_stairs', roof_full='minecraft:bricks', roof_slab='minecraft:brick_slab', door='spruce', glass='minecraft:orange_stained_glass_pane',
              light='minecraft:lantern[hanging=true]', stair='minecraft:spruce_stairs', flat='minecraft:smooth_stone', rail='minecraft:spruce_fence')]
P_ANC = Pal(found='minecraft:cobbled_deepslate', floor='minecraft:deepslate_tiles', wall='minecraft:deepslate_bricks', pillar='minecraft:polished_deepslate', band='minecraft:chiseled_deepslate',
            roof='minecraft:deepslate_brick_stairs', roof_full='minecraft:deepslate_bricks', roof_slab='minecraft:deepslate_brick_slab', door='dark_oak', glass='minecraft:cyan_stained_glass_pane',
            light='minecraft:soul_lantern[hanging=true]', stair='minecraft:deepslate_brick_stairs', flat='minecraft:deepslate_tiles', rail='minecraft:dark_oak_fence')
P_MINE = Pal(found='minecraft:cobblestone', floor='minecraft:spruce_planks', wall='minecraft:spruce_planks', pillar='minecraft:stripped_spruce_log', band='minecraft:stripped_spruce_log',
             roof='minecraft:spruce_stairs', roof_full='minecraft:spruce_planks', roof_slab='minecraft:spruce_slab', door='spruce', glass='minecraft:glass_pane',
             light='minecraft:lantern[hanging=true]', stair='minecraft:spruce_stairs', flat='minecraft:spruce_planks', rail='minecraft:spruce_fence')
P_LAB = Pal(found='minecraft:calcite', floor='minecraft:smooth_quartz', wall='minecraft:white_concrete', pillar='minecraft:polished_diorite', band='minecraft:amethyst_block',
            roof='minecraft:quartz_stairs', roof_full='minecraft:quartz_block', roof_slab='minecraft:quartz_slab', door='birch', glass='minecraft:purple_stained_glass_pane',
            light='minecraft:sea_lantern', stair='minecraft:quartz_stairs', flat='minecraft:smooth_quartz', rail='minecraft:iron_bars')
P_MUSH = Pal(found='minecraft:moss_block', floor='minecraft:oak_planks', wall='minecraft:mushroom_stem', pillar='minecraft:oak_log', band='minecraft:stripped_oak_log',
             roof='minecraft:mangrove_stairs', roof_full='minecraft:red_mushroom_block', roof_slab='minecraft:mangrove_slab', door='mangrove', glass='minecraft:glass_pane',
             light='minecraft:shroomlight', stair='minecraft:oak_stairs', flat='minecraft:moss_block', rail='minecraft:mangrove_fence')

def site_y(x1, z1, x2, z2):
    hs = sorted(G.h(x, z) for x in range(x1, x2 + 1) for z in range(z1, z2 + 1))
    return hs[len(hs) // 2]
def dims(w, d, r): return (w, d) if r % 2 == 0 else (d, w)
def tall(floors, fh, roof, w, d):
    return floors * fh + (2 if roof in ('flat', 'terrace') else (min(w, d) + 3) // 2 + 2) + 1
def place_building(x0, z0, w, d, r, P, y=None, **kw):
    W, D = dims(w, d, r)
    need = tall(kw.get('floors', 1), kw.get('fh', 4), kw.get('roof', 'gable'), W, D) + (2 if kw.get('roof_access') else 0)
    if not headroom(x0 - 2, z0 - 2, x0 + W + 1, z0 + D + 1, need): return None
    if not kit.free(x0 - 1, z0 - 1, x0 + W, z0 + D, kw.get('margin', 1), kw.get('edge', 8)): return None
    yy = site_y(x0, z0, x0 + W - 1, z0 + D - 1) if y is None else y
    level_site(kit, G, x0 - 2, z0 - 2, x0 + W + 1, z0 + D + 1, yy, 'minecraft:stone', P.found, 1, clear_to=yy + need)
    f = building(kit, x0, z0, w, d, r, yy, P, **kw)
    if f is None: return None
    return f

def try_build(cx, cz, rad, w, d, P, tries=60, **kw):
    for t in range(tries):
        a = rng.random() * 2 * math.pi; rr = rad * math.sqrt(rng.random())
        x, z = int(cx + rr * math.cos(a)), int(cz + rr * math.sin(a))
        f = place_building(x, z, w, d, int(rng.integers(0, 4)), P, **kw)
        if f: return f
    return None

CHEST_BUDGET = [160]
def nch(k=1):
    c = max(0, min(k, CHEST_BUDGET[0])); CHEST_BUDGET[0] -= c; return c

def lamp_post(x, z, mat='minecraft:stone_brick_wall', light='minecraft:lantern[hanging=false]', force=False):
    if kit.claimed[x + OFF, z + OFF] and not force: return False
    if not OPEN[x + OFF, z + OFF]: return False
    y = G.h(x, z)
    if CE[x + OFF, z + OFF] - y < 6: return False
    kit.lamp(x, y + 1, z, mat, light)
    kit.claimed[x + OFF, z + OFF] = True
    return True

# ====================================================================== 中央：地底の大広場（8本の石柱・ランプの輪・屋台）
TF = -30
def pol(r, deg): return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))
LAMP = 'minecraft:sea_lantern'
LAMPS = {}
for name, r_, n_ in (('A', 6, 12), ('B', 11, 18), ('C', 21, 30)):
    pts = []
    for k in range(n_):
        x, z = pol(r_, 360 * k / n_); x, z = int(round(x)), int(round(z))
        if any((x, z) == (p[0], p[2]) for p in pts): continue
        kit.put(x, TF, z, LAMP); pts.append((x, TF, z, 'minecraft:polished_deepslate'))
    LAMPS[name] = pts
pts = []
for k in range(12):
    x, z = pol(8, 30 * k); x, z = int(round(x)), int(round(z))
    c = int(CE[x + OFF, z + OFF]); kit.put(x, c, z, LAMP); pts.append((x, c, z, 'minecraft:deepslate'))
LAMPS['D'] = pts
# 1.9.308：広場の床の中央に「OA」のロゴ（床と同じ高さ。ランプは残す）
mb.oa_logo_floor(kit, 0, 0, TF, back='minecraft:polished_blackstone', rim='minecraft:polished_deepslate')
for k in range(8):   # 天井まで届く石柱（3×3）
    px, pz = pol(15, 22.5 + 45 * k); px, pz = int(round(px)), int(round(pz))
    for a in range(3):
        for b in range(3):
            x, z = px + a, pz + b
            kit.col(x, z, TF + 1, int(CE[x + OFF, z + OFF]) - 1, 'minecraft:polished_deepslate' if (a, b) != (1, 1) else 'minecraft:deepslate_tiles')
            kit.claimed[x + OFF, z + OFF] = True
    kit.put(px + 1, TF + 4, pz - 1, 'minecraft:soul_lantern[hanging=false]') if cv.get(px + 1, TF + 4, pz - 1) == 'minecraft:air' else None
kit.claimed[np.hypot(X, Z) < 24] = True
# 市場の屋台（外側の輪 r 26〜32）
def stall(x, z, r, col):
    f = Frame(kit, x, TF, z, 5, 4, r)
    if not kit.reserve(*f.bbox(), 'stall', '屋台', 'cover', 1, 0): return False
    for (a, b) in ((0, 0), (4, 0), (0, 3), (4, 3)): f.box(a, 1, b, a, 3, b, 'minecraft:spruce_fence')
    for a in range(5):
        for b in range(4): f.put(a, 4, b, f'minecraft:{col}_wool')
    for a in range(1, 4): f.put(a, 1, 3, 'minecraft:barrel[facing=up,open=false]')
    for (a, b) in ((0, 0), (4, 0), (0, 3), (4, 3)): kit.post(*f.at(a, 1, b)); kit.post(*f.at(a, 2, b)); kit.post(*f.at(a, 3, b))
    return f
for k in range(10):
    x, z = pol(29, 18 + 36 * k); stall(int(x) - 2, int(z) - 2, k % 4, ['red', 'yellow', 'blue', 'lime', 'orange'][k % 5])
for (x, z, f_) in ((0, 18, 'south'), (18, 0, 'east'), (-18, 0, 'west'), (0, -18, 'north')):
    if kit.chest(x, TF + 1, z, f_, rich=True): nch()
place(0, 0, '地底の大広場', 'large')

# ====================================================================== 北西：地底都市（下の街・上の段の街）
cx, cz = CITY['c']
# 下の街：通り（石レンガの道）に沿って家と店。通りは2本（x方向・z方向）
for x in range(cx - 70, cx + 70):
    for z in range(cz - 2, cz + 3):
        if OPEN[x + OFF, z + OFF] and not TERR[x + OFF, z + OFF]: cv.put(x, G.h(x, z), z, 'minecraft:polished_andesite' if abs(z - cz) < 2 else 'minecraft:stone_bricks'); kit.claimed[x + OFF, z + OFF] = True
for z in range(cz - 24, cz + 60):
    for x in range(cx - 2, cx + 3):
        if OPEN[x + OFF, z + OFF] and not TERR[x + OFF, z + OFF]: cv.put(x, G.h(x, z), z, 'minecraft:polished_andesite' if abs(x - cx) < 2 else 'minecraft:stone_bricks'); kit.claimed[x + OFF, z + OFF] = True
for i in range(-64, 66, 12):
    lamp_post(cx + i, cz - 2, force=True); lamp_post(cx + i + 6, cz + 2, force=True)
CITY_PLANS = [(11, 9, 2, 'gable', 'house'), (13, 10, 3, 'flat', 'office'), (12, 9, 2, 'hip', 'house'), (14, 11, 2, 'gable', 'shop'), (10, 8, 2, 'gable', 'house'), (12, 12, 3, 'terrace', 'office')]
NAMES = {'house': '家', 'office': '集会所', 'shop': '店'}
cb = 0
for row in (-1, 1):
    for xs in range(cx - 68, cx + 60, 15):
        if abs(xs - cx) < 8: continue
        plan = CITY_PLANS[cb % len(CITY_PLANS)]; w, d, fl, rf, it = plan
        z0 = cz - 4 - d if row < 0 else cz + 4
        f = place_building(xs, z0, w, d, 0 if row > 0 else 2, P_CITY[cb % len(P_CITY)], floors=fl, roof=rf, roof_access=(rf == 'terrace'), name=NAMES[it], kind='cave_' + it,
                           interior=it if it != 'shop' else 'shop', chests=nch(1), edge=8)
        cb += 1
for zs in range(cz + 10, cz + 56, 15):
    for side in (-1, 1):
        plan = CITY_PLANS[cb % len(CITY_PLANS)]; w, d, fl, rf, it = plan
        x0 = cx - 4 - d if side < 0 else cx + 4
        place_building(x0, zs, w, d, 1 if side > 0 else 3, P_CITY[cb % len(P_CITY)], floors=fl, roof=rf, roof_access=(rf == 'terrace'), name=NAMES[it], kind='cave_' + it,
                       interior=it, chests=nch(1), edge=8)
        cb += 1
# 都市の中央の時計塔の広場（大通りの交差点）
for (dx, dz) in ((6, 6), (-6, 6), (6, -6), (-6, -6)): lamp_post(cx + dx, cz + dz)
# 上の段の街
TZ0 = CITY['c'][1] - 26
ty = -18
for xs in range(cx - 60, cx + 60, 14):
    plan = CITY_PLANS[(cb + 2) % len(CITY_PLANS)]; w, d, fl, rf, it = plan
    for zz in (TZ0 - 3 - d, TZ0 - 17 - d):
        f = place_building(xs, zz, w, d, 2, P_CITY[(cb + 1) % len(P_CITY)], floors=min(fl, 2), roof='flat', name=NAMES[it], kind='cave_' + it, interior=it, chests=nch(1), edge=8)
        cb += 1
# 上の段の縁の手すり（壁）と、下から上がる階段・はしご
def cliff_cells():
    out = []
    for (x, z) in zip(*np.nonzero(TERR)):
        x, z = int(x) - OFF, int(z) - OFF
        if OPEN[x + OFF, z + 1 + OFF] and not TERR[x + OFF, z + 1 + OFF]: out.append((x, z))
    return out
CLIFF = sorted(cliff_cells())
def stair_ramp(x0, zc):
    """上の段の縁 (x0..x0+2, zc) へ、南の下の街から12段の階段（3マス幅）。"""
    yb = G.h(x0 + 1, zc + 13); yt = -18
    rise = yt - yb
    if rise < 4 or rise > 14: return False
    for a in range(3):
        if not all(OPEN[x0 + a + OFF, zc + k + OFF] and not TERR[x0 + a + OFF, zc + k + OFF] for k in range(1, rise + 2)): return False
    if kit.claimed[x0 - 1 + OFF:x0 + 4 + OFF, zc + 1 + OFF:zc + rise + 2 + OFF].any(): return False
    for i in range(rise):
        z = zc + rise - i; y = yb + 1 + i
        for a in range(3):
            x = x0 + a
            kit.col(x, z, yb, y - 1, 'minecraft:stone_bricks')
            kit.put(x, y, z, 'minecraft:stone_brick_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]')
            kit.col(x, z, y + 1, y + 3, 'minecraft:air')
            kit.clear_need(x, y + 1, z)
        for a in (-1, 3):   # 両側の壁
            x = x0 + a
            kit.col(x, z, yb, y, 'minecraft:stone_bricks'); kit.put(x, y + 1, z, 'minecraft:stone_brick_wall')
    for k in range(1, rise + 2): kit.claimed[x0 - 1 + OFF:x0 + 4 + OFF, zc + k + OFF] = True
    for a in range(3): kit.col(x0 + a, zc, yt + 1, yt + 3, 'minecraft:air')
    return True
ramps = 0; lifts = 0
for xs in (cx - 46, cx - 6, cx + 34):
    for dx in range(0, 14):
        cand = [c for c in CLIFF if c[0] == xs + dx]
        if cand and stair_ramp(cand[0][0], cand[0][1]): ramps += 1; break
for xs in (cx - 26, cx + 14, cx + 54, cx - 62):
    for dx in range(0, 10):
        cand = [c for c in CLIFF if c[0] == xs + dx]
        if not cand: continue
        x, z = cand[0]
        if kit.claimed[x + OFF, z + 1 + OFF] or kit.claimed[x + OFF, z + 2 + OFF]: continue
        yb = G.h(x, z + 1)
        for yy_ in range(yb + 1, -17): kit.put(x, yy_, z + 1, 'minecraft:ladder[facing=south,waterlogged=false]')
        kit.put(x, -17, z, 'minecraft:air'); kit.put(x, -16, z, 'minecraft:air')
        kit.claimed[x - 1 + OFF:x + 2 + OFF, z + 1 + OFF:z + 3 + OFF] = True
        lifts += 1; break
# 段の縁に手すり（はしご・階段の所は空ける）
for (x, z) in CLIFF:
    if cv.get(x, -17, z) == 'minecraft:air' and not kit.claimed[x + OFF, z + 1 + OFF] and 'ladder' not in cv.get(x, -18, z + 1):
        if not any('ladder' in cv.get(x, -18, z + 1 + q) or 'stairs' in cv.get(x, -18, z + 1 + q) for q in (0, 1)):
            kit.put(x, -17, z, 'minecraft:stone_brick_wall')
print('city ramps', ramps, 'lifts', lifts)
place(cx, cz + 10, '地底都市', 'large'); place(cx, TZ0 - 20, '都市の上の段', 'medium')
# 1.9.311：古い地下水路。下の街の北の崖（上の段の壁）から北へまっすぐ進み、途中で東へ直角に曲がって地底鉄道の駅へ。崖の西寄りにも入口（2本目）
def aq_cliff(x):
    zs = [c[1] for c in CLIFF if c[0] == x]
    return max(zs) if zs else None
def aq_foot_ok(x, zc):
    for o in range(-4, 5):
        if not OPEN[x + o + OFF, zc + 1 + OFF] or TERR[x + o + OFF, zc + 1 + OFF]: return False
        for k in (1, 2, 3):
            y = G.h(x + o, zc + k)
            if not all(passable(cv.get(x + o, y + h, zc + k)) for h in (1, 2)): return False
        if not passable(cv.get(x + o, G.h(x + o, zc + 1) + 1, zc)) and cv.get(x + o, G.h(x + o, zc + 1) + 1, zc) not in ('minecraft:stone', 'minecraft:deepslate', 'minecraft:stone_bricks', 'minecraft:stone_brick_wall'): return False
    return True
def aq_pick(x0, span):
    for d in sorted(range(-span, span + 1), key=abs):
        x = x0 + d; zc = aq_cliff(x)
        if zc is not None and aq_foot_ok(x, zc): return x, zc
    return None
AQ = []
e1 = aq_pick(cx, 10)
if e1: AQ.append(e1)
e2 = aq_pick(cx - 20, 6) if e1 else None
if e2 and abs(e2[0] - e1[0]) >= 12: AQ.append(e2)
AQ_BR = ['minecraft:stone_bricks', 'minecraft:mossy_stone_bricks', 'minecraft:cracked_stone_bricks', 'minecraft:mossy_cobblestone']
def aq_brick(): r = rng.random(); return AQ_BR[0] if r < 0.45 else AQ_BR[1] if r < 0.75 else AQ_BR[2] if r < 0.93 else AQ_BR[3]
AQ_LEN = 0
if AQ:
    st9 = AREAS[9]
    F = min(G.h(x, zc + 1) for x, zc in AQ)
    ZT = min(st9['c'][1], min(zc for _, zc in AQ) - 12)
    xw = min(x for x, _ in AQ)
    # 駅の入口：z=ZT を東へ進み、最初に駅の空洞に入る x
    xe = None
    for x in range(xw, st9['c'][0]):
        if OPEN[x + OFF, ZT + OFF] and AREA[x + OFF, ZT + OFF] == 9: xe = x; break
    if xe is not None:
        ft = int(FL[xe + OFF, ZT + OFF]); rise = max(0, ft - F)
        lvl = {}; cells = {}   # 中心線 (x, z) → 床の高さ、向き
        for x, zc in AQ:
            for z in range(zc + 1, ZT - 1, -1): cells[(x, z)] = 'z'; lvl[(x, z)] = F
        for x in range(xw - 0, xe):
            cells[(x, ZT)] = 'x'; lvl[(x, ZT)] = F + max(0, min(rise, x - (xe - rise - 1)))
        AIRC = {}; CH = set(); FLOORC = {}
        for (x, z), ax in cells.items():
            f = lvl[(x, z)]
            for o in range(-3, 4):
                p = (x + o, z) if ax == 'z' else (x, z + o)
                FLOORC[p] = min(FLOORC.get(p, 99), f)
                AIRC[p] = max(AIRC.get(p, -99), f + (5 if abs(o) <= 2 else 4))
                stairs_end = ax == 'x' and x >= xe - rise - 3
                entry_end = ax == 'z' and z >= max(zc_ for xx, zc_ in AQ if xx == x) - 1
                if abs(o) <= 1 and not stairs_end and not entry_end and f == F: CH.add(p)
        # 床と空間
        for (x, z), f in FLOORC.items():
            for y in range(f + 1, AIRC[(x, z)] + 1): cv.put(x, y, z, 'minecraft:air')
            if (x, z) in CH:
                cv.put(x, f, z, 'minecraft:water'); cv.put(x, f - 1, z, aq_brick())
            else:
                cv.put(x, f, z, aq_brick())
                if cv.get(x, f - 1, z) == 'minecraft:air': cv.put(x, f - 1, z, aq_brick())
            kit.claimed[x + OFF, z + OFF] = True
        # 駅の手前の上り（東向きの階段）
        for x in range(xe - rise, xe):
            f = lvl[(x, ZT)]
            for o in range(-3, 4): cv.put(x, f, ZT + o, 'minecraft:stone_brick_stairs[facing=east,half=bottom,shape=straight,waterlogged=false]')
        # 壁と天井（岩だった所だけ古いレンガに。もとから空洞の所は開けたまま）
        for (x, z), f in FLOORC.items():
            top = AIRC[(x, z)]
            for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                q = (x + dx, z + dz)
                if q in FLOORC: continue
                for y in range(f, top + 2):
                    if not passable(cv.get(q[0], y, q[1])) and 'water' not in cv.get(q[0], y, q[1]): cv.put(q[0], y, q[1], aq_brick())
            if not passable(cv.get(x, top + 1, z)): cv.put(x, top + 1, z, aq_brick())
        # 明かり：中心線の8マスごとに天井からランタン、壁の苔
        n_ = 0
        for (x, z), ax in sorted(cells.items()):
            n_ += 1
            if n_ % 8 == 0:
                for o in (-2, 2):
                    p = (x + o, z) if ax == 'z' else (x, z + o)
                    if p in AIRC and cv.get(p[0], AIRC[p], p[1]) == 'minecraft:air' and not passable(cv.get(p[0], AIRC[p] + 1, p[1])):
                        cv.put(p[0], AIRC[p], p[1], 'minecraft:lantern[hanging=true,waterlogged=false]')
        for x, zc in AQ:   # 入口のアーチ（崖の面）
            for o in (-4, 4): kit.col(x + o, zc + 1, F, F + 5, 'minecraft:chiseled_stone_bricks', lock=False) if passable(cv.get(x + o, F + 1, zc + 1)) is False else None
        AQ_LEN = len(cells)
        place(AQ[0][0], (AQ[0][1] + ZT) // 2, '古い地下水路', 'small')
print('aqueduct entrances', len(AQ), 'cells', AQ_LEN)

# ====================================================================== 北東：紫水晶の晶洞
ac = AREAS[3]['c']
LAB = try_build(ac[0], ac[1], 22, 16, 12, P_LAB, floors=2, fh=4, roof='flat', name='結晶研究所', kind='crystal_lab', interior='lab', chests=nch(2), rich=True)
for t in range(900):
    x, z = int(ac[0] + rng.integers(-50, 51)), int(ac[1] + rng.integers(-48, 49))
    if not cv.inb(x, z) or not OPEN[x + OFF, z + OFF] or AREA[x + OFF, z + OFF] != 3: continue
    c = int(CE[x + OFF, z + OFF])
    if rng.random() < 0.5:   # 天井の結晶
        kit.put(x, c, z, 'minecraft:amethyst_block' if rng.random() < .7 else 'minecraft:budding_amethyst')
        if cv.get(x, c - 1, z) == 'minecraft:air' and c - 1 - G.h(x, z) > 4: kit.put(x, c - 1, z, 'minecraft:amethyst_cluster[facing=down,waterlogged=false]')
    elif not kit.claimed[x + OFF, z + OFF] and rng.random() < 0.25:   # 床の結晶の柱（遮蔽物）
        if mb._fp(kit, x, z, x + 1, z + 1, 'crystal', 1):
            y = G.h(x, z); h = int(rng.integers(3, 7))
            for (a, b) in ((0, 0), (1, 0), (0, 1), (1, 1)):
                if (a, b) == (0, 0) or rng.random() < 0.6: kit.col(x + a, z + b, G.h(x + a, z + b) + 1, y + h - (a + b), 'minecraft:amethyst_block')
            kit.put(x, y + h + 1, z, 'minecraft:amethyst_cluster[facing=up,waterlogged=false]')
for i in range(3): try_build(ac[0], ac[1], 34, 9, 7, P_LAB, floors=1, fh=5, roof='flat', name='採掘小屋', kind='crystal_hut', interior='lab', chests=nch(1))
place(ac[0], ac[1], '紫水晶の晶洞', 'large')

# ====================================================================== 東：廃坑（坑木・線路・下の坑道）
mc = AREAS[4]['c']
for t in range(140):
    x, z = int(mc[0] + rng.integers(-40, 41)), int(mc[1] + rng.integers(-58, 59))
    if not cv.inb(x, z) or AREA[x + OFF, z + OFF] != 4 or kit.claimed[x - 2 + OFF:x + 3 + OFF, z + OFF].any(): continue
    y = G.h(x, z); c = int(CE[x + OFF, z + OFF])
    if c - y < 6 or c - y > 14: continue
    if not all(OPEN[x + a + OFF, z + OFF] and abs(G.h(x + a, z) - y) <= 1 for a in range(-2, 3)): continue
    if not mb._fp(kit, x - 2, z, x + 2, z, 'mine_support', 1): continue
    top_ = min(int(CE[x + a + OFF, z + OFF]) for a in range(-2, 3)) - 1
    for a in (-2, 2): kit.col(x + a, z, G.h(x + a, z) + 1, top_, 'minecraft:stripped_spruce_log[axis=y]')
    for a in range(-2, 3): kit.put(x + a, top_, z, 'minecraft:spruce_planks')
    kit.put(x, top_ - 1, z, 'minecraft:lantern[hanging=true]')
# 線路（南北）
for z in range(mc[1] - 56, mc[1] + 57):
    x = mc[0] - 6
    if OPEN[x + OFF, z + OFF] and AREA[x + OFF, z + OFF] == 4 and not kit.claimed[x + OFF, z + OFF]:
        kit.put(x, G.h(x, z) + 1, z, 'minecraft:rail[shape=north_south,waterlogged=false]'); kit.claimed[x + OFF, z + OFF] = True
for i in range(5): try_build(mc[0], mc[1], 40, 9 + i % 3, 7, P_MINE, floors=1, fh=5, roof='gable', name=['坑夫の小屋', '道具小屋', '詰所', '倉庫', '選鉱場'][i], kind='mine_hut', interior=['house', 'factory', 'hall', 'factory', 'factory'][i], chests=nch(1))
# 下の坑道（床 -37）：廃坑の真下を南北に。はしご2本と坂でつなぐ
GY = -37
gal = []
for z in range(mc[1] - 46, mc[1] + 47):
    for x in range(mc[0] + 8, mc[0] + 13):
        kit.col(x, z, GY + 1, GY + 4, 'minecraft:air'); cv.put(x, GY, z, 'minecraft:gravel' if (x + z) % 3 else 'minecraft:cobblestone')
    if z % 10 == 0:
        for x in (mc[0] + 8, mc[0] + 12): kit.col(x, z, GY + 1, GY + 3, 'minecraft:stripped_spruce_log[axis=y]')
        for x in range(mc[0] + 8, mc[0] + 13): kit.put(x, GY + 4, z, 'minecraft:spruce_planks')
        kit.put(mc[0] + 10, GY + 3, z, 'minecraft:lantern[hanging=true]')
    kit.put(mc[0] + 10, GY + 1, z, 'minecraft:rail[shape=north_south,waterlogged=false]') if z % 10 else None
    gal.append(z)
# はしご（上の床からの縦穴、北と南の端）
for zs in (mc[1] - 44, mc[1] + 44):
    x = mc[0] + 13
    top_y = G.h(x, zs) if OPEN[x + OFF, zs + OFF] else None
    if top_y is None: continue
    kit.col(x, zs, GY + 1, top_y + 3, 'minecraft:air')
    kit.col(x + 1, zs, GY + 1, top_y, 'minecraft:stone')
    for yy_ in range(GY + 1, top_y + 1): kit.put(x, yy_, zs, 'minecraft:ladder[facing=west,waterlogged=false]')
    kit.claimed[x - 1 + OFF:x + 2 + OFF, zs - 1 + OFF:zs + 2 + OFF] = True
# 坂（中ほど：西から東へ下る）
zr = mc[1]
yb = G.h(mc[0] - 14, zr)
for i in range(0, 2 * (yb - GY) + 40):   # 1.9.311：坑道（x=mc+8〜12）まで続ける（以前は2マス手前で止まり、深層岩の壁が残っていた）
    x = mc[0] - 14 + i; y = yb - i // 2
    if y < GY: y = GY
    for dz in (-1, 0, 1):
        kit.col(x, zr + dz, y + 1, y + 4, 'minecraft:air'); cv.put(x, y, zr + dz, 'minecraft:cobblestone')
        kit.claimed[x + OFF, zr + dz + OFF] = True
    if x >= mc[0] + 12: break
for zc_ in (mc[1] - 30, mc[1] - 10, mc[1] + 20, mc[1] + 38):
    if CHEST_BUDGET[0] > 0 and kit.chest(mc[0] + 9, GY + 1, zc_, 'east'): nch()
place(mc[0], mc[1], '廃坑', 'large'); place(mc[0] + 10, mc[1], '下の坑道', 'medium')

# ====================================================================== 南東：地底湖（橋・島の遺跡・舟小屋）
landM = OPEN & ~WATERM & LAKE
isleM = ISLE.copy()
shoreM = landM & ~ISLE
TOPL = lambda x, z: max(int(FL[x + OFF, z + OFF]) + 1, WL + 2) if cv.inb(x, z) and OPEN[x + OFF, z + OFF] and not WATERM[x + OFF, z + OFF] else None
nbr = 0
kit.claimed[WATERM] = False
for k in range(8):
    if nbr >= 3: break
    ang = 20 + 45 * k
    ex, ez = lc[0] + 52 * 1.1 * math.cos(math.radians(ang)), lc[1] + 36 * 1.1 * math.sin(math.radians(ang))
    r_ = ck.bridge_between(kit, shoreM, isleM, (int(ex), int(ez)), (lc[0] + 8, lc[1] + 2), TOPL, 3, ['wood', 'stone', 'rope', 'deep'][nbr % 4], max_slope=0.15)
    nbr += 1 if r_ else 0
kit.claimed[WATERM] = True
print('lake bridges', nbr)
# 島の遺跡（崩れた柱の輪と、中央の祠）
ic = (lc[0] + 8, lc[1] + 2)
for k in range(10):
    x, z = pol(8, 36 * k); x, z = int(round(x)) + ic[0], int(round(z)) + ic[1]
    if ISLE[x + OFF, z + OFF] and not kit.claimed[x + OFF, z + OFF]:
        h = int(rng.integers(2, 6)); kit.col(x, z, WL + 2, WL + 1 + h, 'minecraft:mossy_stone_bricks' if k % 2 else 'minecraft:cracked_stone_bricks')
        kit.claimed[x + OFF, z + OFF] = True; kit.covers['ruin_pillar'] += 1
SHR = place_building(ic[0] - 3, ic[1] - 3, 7, 7, 0, P_CITY[2], y=WL + 1, floors=1, fh=5, roof='hip', name='島の祠', kind='shrine', interior='hall', chests=nch(1), rich=True, edge=0, margin=0)
for i in range(3): try_build(lc[0] - 30 + i * 30, lc[1] - 42 + (i % 2) * 6, 10, 9, 7, P_MINE, floors=1, fh=5, roof='gable', name='舟小屋' if i == 1 else '漁師の小屋', kind='boathouse', interior='house', chests=nch(1))
place(lc[0], lc[1], '地底湖', 'large')

# ====================================================================== 南西：古代遺跡（深層岩の神殿・崩れた家・スカルク）
an = AREAS[6]['c']
TEM = try_build(an[0], an[1], 10, 21, 15, P_ANC, floors=2, fh=5, roof='flat', name='古代の神殿', kind='ancient_temple', interior='hall', chests=nch(2), rich=True)
for i in range(7):
    try_build(an[0], an[1], 46, [9, 11, 10][i % 3], [8, 9, 7][i % 3], P_ANC, floors=1 + (i % 2), fh=5, roof=['flat', 'hip', 'gable'][i % 3], name=['崩れた家', '古代の倉', '古代の塔'][i % 3], kind='ancient_house', interior=['hall', 'factory', 'house'][i % 3], chests=nch(1))
for t in range(500):
    x, z = int(an[0] + rng.integers(-66, 67)), int(an[1] + rng.integers(-60, 61))
    if not cv.inb(x, z) or AREA[x + OFF, z + OFF] != 6 or kit.claimed[x + OFF, z + OFF]: continue
    y = G.h(x, z)
    r = rng.random()
    if r < 0.5: cv.put(x, y, z, 'minecraft:sculk')
    elif r < 0.56 and cv.get(x, y + 1, z) == 'minecraft:air': kit.put(x, y + 1, z, 'minecraft:sculk_sensor[sculk_sensor_phase=inactive,power=0,waterlogged=false]'); kit.claimed[x + OFF, z + OFF] = True
    elif r < 0.62 and cv.get(x, y + 1, z) == 'minecraft:air': kit.put(x, y + 1, z, 'minecraft:sculk_vein[down=true,up=false,north=false,south=false,east=false,west=false,waterlogged=false]')
    elif r < 0.8:   # 崩れた深層岩の壁（遮蔽物）
        mb.low_wall(kit, G, x, z, int(rng.integers(3, 7)), ['x', 'z'][int(rng.integers(0, 2))], 'minecraft:cracked_deepslate_bricks', 'minecraft:deepslate_brick_slab', 'ruin_wall')
place(an[0], an[1], '古代遺跡', 'large'); place(TEM.at(10, 0, 7)[0] if TEM else an[0], TEM.at(10, 0, 7)[2] if TEM else an[1], '古代の神殿', 'medium')

# ====================================================================== 南：繁茂した洞窟（キノコ農場の村）
lu = AREAS[7]['c']
for i in range(5): try_build(lu[0], lu[1], 28, [9, 10, 11][i % 3], [8, 8, 9][i % 3], P_MUSH, floors=1 + (i == 2), fh=5, roof=['gable', 'hip', 'gable'][i % 3], name=['キノコ農家', '倉', '村長の家', '農家', '物置'][i], kind='mush_house', interior='house', chests=nch(1))
for t in range(700):
    x, z = int(lu[0] + rng.integers(-40, 41)), int(lu[1] + rng.integers(-34, 35))
    if not cv.inb(x, z) or AREA[x + OFF, z + OFF] != 7 or kit.claimed[x + OFF, z + OFF]: continue
    y = G.h(x, z); c = int(CE[x + OFF, z + OFF]); r = rng.random()
    if r < 0.35 and cv.get(x, y + 1, z) == 'minecraft:air': kit.soft_put(x, y + 1, z, ['minecraft:moss_carpet', 'minecraft:azalea', 'minecraft:flowering_azalea', 'minecraft:short_grass'][int(rng.integers(0, 4))])
    elif r < 0.55:   # 天井からのつる（光る実）
        for k in range(1, min(5, c - y - 4)):
            kit.soft_put(x, c - k, z, 'minecraft:cave_vines[berries=true,age=25]' if k == min(4, c - y - 5) else 'minecraft:cave_vines_plant[berries=true]')
    elif r < 0.62:   # 巨大キノコ（遮蔽物）
        if kit.claimed[x - 3 + OFF:x + 4 + OFF, z - 3 + OFF:z + 4 + OFF].any() or c - y < 9: continue
        h = int(rng.integers(4, 7)); red = rng.random() < 0.5
        kit.col(x, z, y + 1, y + h, 'minecraft:mushroom_stem')
        for a in range(-2, 3):
            for b in range(-2, 3):
                if abs(a) + abs(b) <= 3: kit.soft_put(x + a, y + h + 1, z + b, 'minecraft:red_mushroom_block' if red else 'minecraft:brown_mushroom_block')
        kit.claimed[x - 1 + OFF:x + 2 + OFF, z - 1 + OFF:z + 2 + OFF] = True; kit.covers['huge_mushroom'] += 1
place(lu[0], lu[1], '繁茂した洞窟', 'medium')

# ====================================================================== 西：鍾乳洞（地熱発電所）
dr = AREAS[8]['c']
GEO = try_build(dr[0], dr[1], 12, 15, 11, P_CITY[1], floors=2, fh=5, roof='flat', name='地熱発電所', kind='geothermal', interior='factory', chests=nch(2))
for i in range(2): try_build(dr[0], dr[1], 30, 9, 7, P_CITY[1], floors=1, fh=5, roof='gable', name='作業員の小屋', kind='geo_hut', interior='house', chests=nch(1))
for t in range(600):
    x, z = int(dr[0] + rng.integers(-36, 37)), int(dr[1] + rng.integers(-46, 47))
    if not cv.inb(x, z) or AREA[x + OFF, z + OFF] != 8: continue
    y = G.h(x, z); c = int(CE[x + OFF, z + OFF])
    if rng.random() < 0.6:   # 天井のつらら
        L = int(rng.integers(1, 4))
        if c - y - L < 5: continue
        for k in range(L):
            th = 'tip' if k == L - 1 else ('frustum' if k else 'base')
            kit.soft_put(x, c - 1 - k, z, f'minecraft:pointed_dripstone[vertical_direction=down,thickness={th},waterlogged=false]')
    elif not kit.claimed[x - 1 + OFF:x + 3 + OFF, z - 1 + OFF:z + 3 + OFF].any():   # 床の石筍の柱（遮蔽物）
        if mb._fp(kit, x, z, x + 1, z + 1, 'stalagmite', 1):
            h = int(rng.integers(3, 8))
            for (a, b) in ((0, 0), (1, 0), (0, 1), (1, 1)):
                if (a, b) == (0, 0) or rng.random() < 0.7: kit.col(x + a, z + b, G.h(x + a, z + b) + 1, y + h - (a + b) * 2, 'minecraft:dripstone_block')
place(dr[0], dr[1], '鍾乳洞', 'medium')

# ====================================================================== 北：地底鉄道の駅
st = AREAS[9]['c']
SY = G.h(st[0], st[1])
if kit.reserve(st[0] - 34, st[1] - 6, st[0] + 34, st[1] + 6, 'station', '地底鉄道の駅', 'building', 0, 6):
    for x in range(st[0] - 46, st[0] + 47):
        for dz in range(-6, 7):
            z = st[1] + dz
            if not OPEN[x + OFF, z + OFF]: continue
            if abs(dz) <= 1:   # 線路の溝
                cv.put(x, SY - 1, z, 'minecraft:gravel'); kit.col(x, z, SY, SY + 4, 'minecraft:air')
                if dz == 0: kit.put(x, SY, z, 'minecraft:rail[shape=east_west,waterlogged=false]')
                kit.claimed[x + OFF, z + OFF] = True
            elif abs(x - st[0]) <= 34:   # ホーム（線路より1段高い）
                cv.put(x, SY, z, 'minecraft:smooth_stone' if abs(dz) > 2 else 'minecraft:yellow_concrete')
                kit.col(x, z, SY + 1, SY + 4, 'minecraft:air')
                kit.claimed[x + OFF, z + OFF] = True
    for x in range(st[0] - 30, st[0] + 31, 10):   # ホームの屋根の柱（ランタン）
        for dz in (-5, 5):
            kit.col(x, st[1] + dz, SY + 1, SY + 4, 'minecraft:polished_andesite'); kit.put(x, SY + 5, st[1] + dz, 'minecraft:smooth_stone_slab') if cv.get(x, SY + 5, st[1] + dz) == 'minecraft:air' else None
            kit.put(x, SY + 3, st[1] + dz + (1 if dz < 0 else -1), 'minecraft:lantern[hanging=false]') if False else None
            kit.post(x, SY + 1, st[1] + dz)
    # 止まった地下鉄の車両（中に入れる、チェスト）
    tx0 = st[0] - 20
    for x in range(tx0, tx0 + 16):
        for dz in (-1, 0, 1):
            z = st[1] + dz
            kit.put(x, SY, z, 'minecraft:iron_block')
            for y in (SY + 1, SY + 2, SY + 3):
                edge_ = abs(dz) == 1 or x in (tx0, tx0 + 15)
                kit.put(x, y, z, ('minecraft:light_gray_concrete' if y != SY + 2 or x % 4 == 0 else 'minecraft:glass') if edge_ else 'minecraft:air')
            kit.put(x, SY + 4, z, 'minecraft:light_gray_concrete')
    for xd in (tx0 + 4, tx0 + 11):
        for y in (SY + 1, SY + 2): kit.put(xd, y, st[1] - 1, 'minecraft:air'); kit.put(xd, y, st[1] + 1, 'minecraft:air')
        kit.clear_need(xd, SY + 1, st[1] - 1); kit.clear_need(xd, SY + 1, st[1] + 1)
    if kit.chest(tx0 + 7, SY + 1, st[1], 'north'): nch()
    kit.covers['subway_car'] += 1
for i in range(3): try_build(st[0], st[1] - 16 if i % 2 else st[1] + 16, 26, 10, 8, P_CITY[i % 3], floors=1, fh=5, roof='flat', name=['駅舎', '切符売り場', '倉庫'][i], kind='station_house', interior='shop', chests=nch(1))
place(st[0], st[1], '地底鉄道の駅', 'medium')

# 空洞のあちこちに追加の建物（作るたびに場所が変わる）
EXTRA = [(2, 6, P_CITY, '家'), (4, 3, [P_MINE], '坑夫の小屋'), (5, 3, [P_MINE, P_CITY[2]], '湖畔の家'), (8, 2, [P_CITY[1]], '観測小屋'), (3, 2, [P_LAB], '採掘小屋'), (9, 2, P_CITY, '詰所'), (7, 2, [P_MUSH], '農家')]
for aid, n, pals, nm in EXTRA:
    c = AREAS[aid]['c']; rad = min(AREAS[aid]['rx'], AREAS[aid]['rz']) - 10
    for i in range(n):
        w, d = [(9, 7), (10, 8), (11, 9), (9, 9)][i % 4]
        try_build(c[0], c[1], rad, w, d, pals[i % len(pals)], tries=40, floors=1 + (i % 2), fh=4, roof=['flat', 'gable', 'hip', 'flat'][i % 4], name=nm, kind='cave_extra',
                  interior=['house', 'hall', 'factory', 'shop'][i % 4], chests=nch(1), edge=8)

# ====================================================================== 小さな部屋（野営地・倉庫・祠など）
ROOM_KINDS = ['野営地', '倉庫', '祠', '見張り小屋', '物置', '休憩所', '採掘場', '避難所']
for i, (rx, rz, f0) in enumerate(ROOMS):
    name = ROOM_KINDS[i % len(ROOM_KINDS)]
    f = None
    if name in ('倉庫', '見張り小屋', '物置', '避難所', '祠'):
        f = try_build(rx, rz, 3, [8, 9, 7][i % 3], 7, [P_CITY[i % 5], P_MINE, P_ANC][i % 3], tries=20, floors=1, fh=4, roof=['flat', 'gable', 'hip'][i % 3], name=name, kind='room_hut',
                      interior=['factory', 'house', 'hall'][i % 3], chests=nch(1), edge=6)
    if f is None:   # 野営地：たき火のかわりにランタン、テントの布、木箱
        if kit.reserve(rx - 3, rz - 3, rx + 3, rz + 3, 'camp', name, 'cover', 0, 6):
            y = G.h(rx, rz)
            for a in range(-2, 3): kit.put(rx + a, y + 3, rz - 2, 'minecraft:white_wool'); kit.put(rx + a, y + 2, rz - 3, 'minecraft:white_wool')
            for a in (-2, 2): kit.col(rx + a, rz - 2, y + 1, y + 2, 'minecraft:spruce_fence'); kit.post(rx + a, y + 1, rz - 2); kit.post(rx + a, y + 2, rz - 2)
            kit.put(rx, y + 1, rz + 2, 'minecraft:lantern[hanging=false]')
            kit.put(rx + 2, y + 1, rz + 1, 'minecraft:barrel[facing=up,open=false]')
            if CHEST_BUDGET[0] > 0 and kit.chest(rx - 2, y + 1, rz + 1, 'east'): nch()
    place(rx, rz, name, 'small')

# ====================================================================== 空洞の中の小さな地点（井戸・野営地・見張り台・祠）
def free_spot(aid, r=4, tries=200):
    c = AREAS[aid]['c']; rad = min(AREAS[aid]['rx'], AREAS[aid]['rz']) - 8
    for t in range(tries):
        a = rng.random() * 2 * math.pi; rr = rad * math.sqrt(rng.random())
        x, z = int(c[0] + rr * math.cos(a)), int(c[1] + rr * math.sin(a))
        if headroom(x - r, z - r, x + r, z + r, 7) and kit.free(x - r, z - r, x + r, z + r, 1, 8): return x, z
    return None
def well(x, z):
    y = G.h(x, z); kit.reserve(x - 2, z - 2, x + 2, z + 2, 'well', '井戸', 'cover', 1, 6)
    level_site(kit, G, x - 2, z - 2, x + 2, z + 2, y, 'minecraft:stone', 'minecraft:cobblestone', 1)
    for a in range(-1, 2):
        for b in range(-1, 2):
            if (a, b) == (0, 0): kit.col(x, z, y - 3, y, 'minecraft:water'); kit.put(x, y + 1, z, 'minecraft:water')   # 1.9.311：水面を縁と同じ高さに（落ちても上がれる）
            else: kit.put(x + a, y + 1, z + b, 'minecraft:cobblestone_wall' if False else 'minecraft:mossy_cobblestone')
    for (a, b) in ((-1, -1), (1, 1)): kit.col(x + a, z + b, y + 2, y + 3, 'minecraft:spruce_fence'); kit.post(x + a, y + 2, z + b); kit.post(x + a, y + 3, z + b)
    for a in range(-1, 2):
        for b in range(-1, 2): kit.put(x + a, y + 4, z + b, 'minecraft:spruce_slab')
    kit.put(x, y + 3, z, 'minecraft:lantern[hanging=true]')
    if CHEST_BUDGET[0] > 0 and kit.chest(x + 2, y + 1, z, 'west'): nch()
def lookout(x, z):
    """見張り台（はしごで上る台。上にチェスト）。"""
    y = G.h(x, z); kit.reserve(x - 2, z - 2, x + 2, z + 2, 'lookout', '見張り台', 'building', 1, 6)
    level_site(kit, G, x - 2, z - 2, x + 2, z + 2, y, 'minecraft:stone', 'minecraft:cobblestone', 1)
    H_ = 5
    for (a, b) in ((-1, -1), (1, -1), (-1, 1), (1, 1)): kit.col(x + a, z + b, y + 1, y + H_, 'minecraft:stripped_spruce_log[axis=y]')
    for a in range(-1, 2):
        for b in range(-1, 2): kit.put(x + a, y + H_ + 1, z + b, 'minecraft:spruce_planks')
    for a in range(-1, 2):
        for b in (-2, 2): kit.put(x + a, y + H_ + 2, z + b, 'minecraft:spruce_fence')
    for b in range(-1, 2): kit.put(x - 2, y + H_ + 2, z + b, 'minecraft:spruce_fence')
    kit.put(x + 2, y + H_ + 2, z - 1, 'minecraft:spruce_fence'); kit.put(x + 2, y + H_ + 2, z + 1, 'minecraft:spruce_fence')
    for (a, b) in ((-2, -2), (2, -2), (-2, 2), (2, 2)): kit.put(x + a, y + H_ + 2, z + b, 'minecraft:spruce_fence')
    for yy_ in range(y + 1, y + H_ + 2): kit.put(x + 2, yy_, z, 'minecraft:ladder[facing=east,waterlogged=false]')
    kit.col(x + 1, z, y + 1, y + H_, 'minecraft:spruce_planks')
    kit.put(x + 2, y + H_ + 2, z, 'minecraft:air')
    if CHEST_BUDGET[0] > 0 and kit.chest(x - 1, y + H_ + 2, z, 'east'): nch()
def shrine(x, z):
    y = G.h(x, z); kit.reserve(x - 2, z - 2, x + 2, z + 2, 'shrine_s', '祠', 'cover', 1, 6)
    level_site(kit, G, x - 2, z - 2, x + 2, z + 2, y, 'minecraft:stone', 'minecraft:polished_deepslate', 1)
    for (a, b) in ((-2, -2), (2, -2), (-2, 2), (2, 2)): kit.col(x + a, z + b, y + 1, y + 3, 'minecraft:deepslate_brick_wall'); [kit.post(x + a, y + k, z + b) for k in (1, 2, 3)]
    for a in range(-2, 3):
        for b in range(-2, 3): kit.put(x + a, y + 4, z + b, 'minecraft:deepslate_brick_slab')
    kit.put(x, y + 1, z - 1, 'minecraft:lodestone'); kit.put(x, y + 2, z - 1, 'minecraft:candle[candles=3,lit=true,waterlogged=false]')
    if CHEST_BUDGET[0] > 0 and kit.chest(x, y + 1, z + 1, 'south'): nch()
SPOTS = [(2, '市場の井戸', well), (2, '都市の見張り台', lookout), (4, '坑道の見張り台', lookout), (5, '釣り場の井戸', well), (6, '遺跡の祠', shrine), (3, '晶洞の祠', shrine),
         (8, '鍾乳洞の見張り台', lookout), (7, '村の井戸', well), (9, '駅の見張り台', lookout), (6, '遺跡の見張り台', lookout), (5, '湖畔の祠', shrine), (4, '坑夫の井戸', well)]
for aid, name, fn in SPOTS:
    p_ = free_spot(aid)
    if p_: fn(*p_); place(p_[0], p_[1], name, 'small')

# ====================================================================== 光（天井に光る石、トンネルにランタン）
for (x, z) in zip(*np.nonzero(OPEN)):
    xx, zz = int(x) - OFF, int(z) - OFF
    a = AREA[x, z]; c = int(CE[x, z])
    stepv = 7 if a else 6
    if (xx * 3 + zz * 5) % stepv or (xx - zz) % stepv: continue
    if cv.get(xx, c, zz) == 'minecraft:air' or kit.locked(xx, c, zz): continue
    if cv.get(xx, c - 1, zz) != 'minecraft:air': continue
    lt = {3: 'minecraft:amethyst_block', 6: 'minecraft:ochre_froglight', 7: 'minecraft:shroomlight'}.get(a, 'minecraft:glowstone' if a else 'minecraft:shroomlight')
    if a == 3: lt = 'minecraft:pearlescent_froglight'
    if a == 6: lt = 'minecraft:verdant_froglight'
    kit.put(xx, c, zz, lt)
for (pts, w) in TUN:
    for (x, z) in ck.line4((int(pts[0][0]), int(pts[0][1])), (int(pts[-1][0]), int(pts[-1][1]))) if len(pts) == 2 else []:
        pass
# トンネルの床の端（光る苔）
for t in range(3000):
    x, z = int(rng.integers(-195, 196)), int(rng.integers(-195, 196))
    if not OPEN[x + OFF, z + OFF] or AREA[x + OFF, z + OFF] != 0 or kit.claimed[x + OFF, z + OFF]: continue
    y = G.h(x, z)
    if cv.get(x, y + 1, z) == 'minecraft:air' and any(not OPEN[x + a + OFF, z + b + OFF] for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
        kit.soft_put(x, y + 1, z, 'minecraft:glow_lichen[down=true,up=false,north=false,south=false,east=false,west=false,waterlogged=false]')

# ====================================================================== 遮蔽物（空洞とトンネル）
def scatter(fn, n, area, tries=9000):
    c = 0; t = 0
    while c < n and t < tries:
        t += 1; x, z = int(rng.integers(-PLAY_HALF + 8, PLAY_HALF - 8)), int(rng.integers(-PLAY_HALF + 8, PLAY_HALF - 8))
        if not OPEN[x + OFF, z + OFF] or WATERM[x + OFF, z + OFF] or not area(x, z): continue
        if CE[x + OFF, z + OFF] - FL[x + OFF, z + OFF] < 6: continue
        if fn(x, z): c += 1
    return c
ANY = lambda x, z: True
INA = lambda *aids: (lambda x, z: AREA[x + OFF, z + OFF] in aids)
STONES = {0: ('stone', 'andesite', 'cobblestone', 'tuff'), 2: ('stone', 'cobblestone', 'andesite'), 4: ('stone', 'cobblestone', 'gravel'), 5: ('stone', 'mossy_cobblestone', 'andesite'),
          6: ('cobbled_deepslate', 'deepslate', 'tuff'), 7: ('moss_block', 'mossy_cobblestone', 'stone'), 8: ('dripstone_block', 'tuff', 'stone'), 9: ('stone', 'andesite'), 3: ('calcite', 'smooth_basalt', 'tuff'), 1: ('deepslate', 'tuff')}
scatter(lambda x, z: mb.boulder(kit, G, x, z, 1.4 + rng.random() * 1.4, STONES[int(AREA[x + OFF, z + OFF])], 'rock', ore=((1 if rng.random() < .5 else 3), 2) if rng.random() < 0.35 else None), 260, ANY)
scatter(lambda x, z: mb.crates(kit, G, x, z, None, 'minecraft:barrel[facing=up,open=false]', 'crates'), 120, INA(0, 2, 4, 9, 1))
scatter(lambda x, z: mb.low_wall(kit, G, x, z, int(rng.integers(3, 7)), ['x', 'z'][int(rng.integers(0, 2))], 'minecraft:stone_bricks', 'minecraft:stone_brick_slab', 'low_wall'), 100, INA(2, 9, 1, 0))
scatter(lambda x, z: mb.low_wall(kit, G, x, z, int(rng.integers(3, 6)), ['x', 'z'][int(rng.integers(0, 2))], 'minecraft:mossy_cobblestone', 'minecraft:mossy_cobblestone_slab', 'ruin_wall'), 80, INA(0, 5, 7))
def minecart(x, z):
    if not mb._fp(kit, x, z, x + 1, z, 'ore_cart', 1): return False
    y = max(G.h(x, z), G.h(x + 1, z)) + 1
    kit.col(x, z, G.h(x, z) + 1, y, 'minecraft:spruce_planks'); kit.col(x + 1, z, G.h(x + 1, z) + 1, y, 'minecraft:barrel[facing=up,open=false]')
    kit.put(x, y + 1, z, 'minecraft:coal_block')
    return True
scatter(minecart, 70, INA(4, 0, 9))
def column(x, z):
    """天井まで届く岩の柱（3×3の欠けた柱）。"""
    if not mb._fp(kit, x - 1, z - 1, x + 1, z + 1, 'rock_column', 1): return False
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            if abs(a) + abs(b) == 2 and rng.random() < 0.6: continue
            c = int(CE[x + a + OFF, z + b + OFF])
            kit.col(x + a, z + b, G.h(x + a, z + b) + 1, c - 1, AREA_WALL[int(AREA[x + OFF, z + OFF])] if AREA_WALL[int(AREA[x + OFF, z + OFF])] != 'minecraft:moss_block' else 'minecraft:stone')
    return True
scatter(column, 70, lambda x, z: AREA[x + OFF, z + OFF] in (2, 4, 5, 6, 8) and CE[x + OFF, z + OFF] - FL[x + OFF, z + OFF] < 20)

# ====================================================================== チェスト（足りない分は物陰に）・鉱石
# 1.9.307：鉱脈の起点（空洞の壁の面、床から1〜3段上で横が空気の岩）。地点の役割の判定にも使う
def cave_seed(x, z):
    if OPEN[x + OFF, z + OFF]: return None
    nb_ = [(a, b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if OPEN[x + a + OFF, z + b + OFF] and not WATERM[x + a + OFF, z + b + OFF]]
    if not nb_: return None
    a, b = nb_[0]; y = int(FL[x + a + OFF, z + b + OFF]) + 1 + ((x * 7 + z * 13) % 3)
    if kit.locked(x, y, z) or cv.get(x + a, y, z + b) != 'minecraft:air': return None
    bl = cv.get(x, y, z)
    if not any(h in bl for h in ('stone', 'deepslate', 'tuff', 'calcite', 'dripstone', 'andesite')) or any(s_ in bl for s_ in ('brick', 'stairs', 'slab', 'wall', 'polished', 'ore')) or not mb._host_ok(bl): return None
    return y

CHEST_SEP = [16]   # 1.9.307：野外のチェストどうしの間隔（『チェストが多い』地点のまわりでは半分）
def ground_chest(x, z):
    if not OPEN[x + OFF, z + OFF] or WATERM[x + OFF, z + OFF]: return False
    y = G.h(x, z)
    if kit.claimed[x - 1 + OFF:x + 2 + OFF, z - 1 + OFF:z + 2 + OFF].any(): return False
    if CE[x + OFF, z + OFF] - y < 4: return False
    if any(abs(x - c[0]) + abs(z - c[2]) < CHEST_SEP[0] for c in cv.chests + cv.riches): return False
    if cv.get(x, y + 1, z) != 'minecraft:air' or not cv.solid(x, y, z): return False
    face = ['north', 'south', 'east', 'west'][int(rng.integers(0, 4))]
    if not kit.chest(x, y + 1, z, face): return False
    kit.claimed[x - 1 + OFF:x + 2 + OFF, z - 1 + OFF:z + 2 + OFF] = True
    bx_, bz_ = {'north': (0, 1), 'south': (0, -1), 'east': (-1, 0), 'west': (1, 0)}[face]
    if cv.get(x + bx_, y + 1, z + bz_) == 'minecraft:air': kit.put(x + bx_, y + 1, z + bz_, 'minecraft:barrel[facing=up,open=false]')
    return True
# 1.9.307：大きな地点の役割（鉱石が多い・チェストが多い）。チェストが多い地点のまわりに先に置く
kit.roles = mb.landmark_roles(kit, seed_fn=cave_seed)
mb.bias_chests(kit, kit.roles, ground_chest, CHEST_SEP)
t = 0
while len(cv.chests) + len(cv.riches) < 165 and t < 40000:
    t += 1; ground_chest(int(rng.integers(-186, 187)), int(rng.integers(-186, 187)))
mb.pick_riches(kit, kit.roles, 12)   # 1.9.307：9→12。チェストが多い地点の近くから優先
# 鉱石：空洞の壁の面（床から1〜3段上で、横が空気の岩）。1.9.307 から鉱脈（かたまり）で、鉱石が多い地点に偏らせる
mb.ore_veins(kit, G, 520, lambda x, z: True, kit.roles, kinds=(1, 3), seed_fn=cave_seed)   # 1.9.309：220→520（洞窟の網で見える岩が増えた分も）

# ====================================================================== 開始地点
cands = []
for x in range(-PLAY_HALF + 16, PLAY_HALF - 15, 4):
    for z in range(-PLAY_HALF + 16, PLAY_HALF - 15, 4):
        if not OPEN[x + OFF, z + OFF] or WATERM[x + OFF, z + OFF] or kit.claimed[x + OFF, z + OFF]: continue
        y = int(FL[x + OFF, z + OFF])
        if CE[x + OFF, z + OFF] - y < 5 or y + 1 + 80 < 46: continue
        b = cv.get(x, y, z)
        if any(k in b for k in ('slab', 'stairs', 'fence', 'wall', 'chest', 'leaves', 'water', 'sculk_sensor')): continue
        if kit.spawn_ok(x, y + 1, z): cands.append((x, y + 1, z))
sp = kit.pick_spawns(cands, n=20, min_sep=34, center_avoid=40)
cv.spawns = [p for p in sp if mb.near_chest(cv, p, 45)]
print('spawn candidates', len(cands), 'chosen', len(cv.spawns))

# 天井のバリア（会場の上へ抜けない）
cv.g[:, :, TOP - Y0] = cv.P('minecraft:barrier')

# ====================================================================== 書き出し
def png_out(path):
    g2 = cv.g.copy()
    yi = np.arange(cv.ny)[None, None, :] + Y0
    cut = np.where(OPEN, CE, Y0 - 1)[:, :, None]
    g2[yi >= cut] = 0
    cv2 = Canvas(Y0, TOP); cv2.g = g2; cv2.pal = cv.pal
    mk.render(cv2, path, 2)
FIN = {}
def finale_files():
    D = f"{ROOT}/data/oa/function/maps/cave"
    def lamp_lines(x, y, z, off, on_cond, off_cond):
        pos = f"~{x} ~{y + 80 - 51} ~{z}"
        return [f"execute {on_cond} if block {pos} {off} run setblock {pos} {LAMP}",
                f"execute {off_cond} if block {pos} {LAMP} run setblock {pos} {off}"]
    FL_ = [f"{HEAD}。洞窟の終盤演出のランプの点滅（finale/cave から、広場の床の立ち位置で0.4秒ごと）",
           "# A（床・半径6）：#fstep 0 だけ点灯／B（床・半径11）：3つおきに回る／C（床・半径21）：逆回り／D（天井・半径8）：#fstep 1 だけ消灯"]
    for (x, y, z, off) in LAMPS['A']: FL_ += lamp_lines(x, y, z, off, 'if score #fstep br.tmp matches 0', 'unless score #fstep br.tmp matches 0')
    for k, (x, y, z, off) in enumerate(LAMPS['B']): FL_ += lamp_lines(x, y, z, off, f'if score #fstep br.tmp matches {k % 3}', f'unless score #fstep br.tmp matches {k % 3}')
    for k, (x, y, z, off) in enumerate(LAMPS['C']): FL_ += lamp_lines(x, y, z, off, f'if score #fstep br.tmp matches {(2 - k) % 3}', f'unless score #fstep br.tmp matches {(2 - k) % 3}')
    for (x, y, z, off) in LAMPS['D']: FL_ += lamp_lines(x, y, z, off, 'unless score #fstep br.tmp matches 1', 'if score #fstep br.tmp matches 1')
    open(f"{D}/finale_lamps.mcfunction", 'w', encoding='utf8').write('\n'.join(FL_) + '\n')
    ON = [f"{HEAD}。終盤演出のランプを全部つけた状態に戻す（br/finale/lamps_on から、広場の床の立ち位置で）"]
    for name in 'ABCD':
        for (x, y, z, off) in LAMPS[name]:
            pos = f"~{x} ~{y + 80 - 51} ~{z}"; ON.append(f"execute if block {pos} {off} run setblock {pos} {LAMP}")
    open(f"{D}/finale_all_on.mcfunction", 'w', encoding='utf8').write('\n'.join(ON) + '\n')
    PL = [f"{HEAD}。広場の8本の石柱に沿って光の柱（finale/cave から、広場の床の立ち位置で）"]
    for k in range(8):
        px, pz = pol(15, 22.5 + 45 * k); px, pz = int(round(px)) + 1, int(round(pz)) + 1
        PL.append(f"particle minecraft:end_rod ~{px} ~6 ~{pz} 0.2 5 0.2 0.01 18 force @a[tag=br.playing,distance=..160]")
    open(f"{D}/finale_pillars.mcfunction", 'w', encoding='utf8').write('\n'.join(PL) + '\n')
# 1.9.311：入ると出られないワームの区間は埋め戻す（ワームが掘った空気のうち、出られない場所につながるもの）
import trapcheck as tc
for _r in range(3):
    trap, groups, _w = tc.find_traps(cv.g, cv.pal, (0, 0))
    seeds = [c for comp in groups if not any('water' in cv.pal[cv.g[q]] for q in comp) and sum(CARVED[q] for q in comp) * 2 >= len(comp) for c in comp]
    if not seeds: break
    refill = 0
    for (x, z, y) in seeds:   # 出られないマスと、その上のワームの空気を埋める
        while y < cv.g.shape[2] and cv.g[x, z, y] == AIR and (CARVED[x, z, y] or (x, z, y) in trap):
            cv.g[x, z, y] = DEEP if y + Y0 < -26 else STONE; refill += 1; y += 1
    print('worm refill', refill)
rep = mb.export(ROOT, 'cave', 'oa:br_cave', '地下会場', cv, kit, PLACES, HEAD, Y0, TOP, SEED, f"{ROOT}/data/oa/function/maps/cave/tiles", 'oa:maps/cave/tiles',
                supply_skip=(), png=None, t0=T0, check_kw=dict(spawns_min=16, border_continuous=False, start=(0, 0)))
finale_files()
if PNG: png_out(PNG)
np.savez_compressed(f"{ROOT}/work/renewal/cave_open.npz", OPEN=OPEN, FL=FL, CE=CE, AREA=AREA)
