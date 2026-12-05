#!/usr/bin/env python3
"""OA Battle Royale 1.9.306: 全マップ共通の建築キット（mapkit.Canvas に描く）。

1.9.305 までの問題と、このキットでの対策：
- 窓が半分・柱だけに見える：板ガラスの接続（north/east/…）が計算されず、1枚だけの板ガラスが細い柱に見えていた。
  → 最後に connect() で柵・板ガラス・鉄格子・塀の接続を周りのブロックから計算し、窓は「壁に沿って両側がつながっている」ことを検査する。
- 孤立した柵：街灯を柵1本で作っていた。→ 街灯は塀＋ランタン（意図した柱として記録）。柵は線（fence_line）でしか置かない。
- 建物どうし・地形との干渉：敷地を予約（reserve）し、重なったら置かない。建物を置いたあとの自然物は soft_put で敷地を避ける。
- 通れない・挟まる：扉の前後・階段の上・通路を「通れるべき所」として記録し、最後にすべて検査する（当たり判定のあるブロックを通れない扱い）。
- 開けないチェスト：真上が空気でない・前に立てない・隣にチェスト（ダブルチェストになると試合の処理が動かない）。
  → chest() が置く前に確かめ、最後にもう一度、置いた数・登録の数・重複・中身を照合する。
- 橋が島を貫く：島の中心どうしを結んでいた。→ bridge_between() は両側の外周の接続地点を探し、その間だけを結ぶ（衝突・段差・頭上を検査）。

建物は「ローカル座標（正面＝+z、幅 w は x、奥行き d は z）」で描き、Frame で回転して置く（ブロックの向きも回す）。
"""
import math, json, re
from collections import deque, Counter
import numpy as np
import mapkit as mk
from mapkit import Canvas, HALF, OFF, N, passable, PLAY_HALF

CW = ['north', 'east', 'south', 'west']


def M(b): return b if b.startswith('minecraft:') else 'minecraft:' + b


def rot_dir(d, r):
    return CW[(CW.index(d) + r) % 4] if d in CW else d


def rot_state(b, r):
    """ブロックの状態を時計回りに r×90° 回す（facing・axis・rotation・rail の shape）。"""
    if r % 4 == 0 or '[' not in b: return b
    name, st = b[:-1].split('[', 1)
    out = []
    for kv in st.split(','):
        k, v = kv.split('=')
        if k == 'facing': v = rot_dir(v, r)
        elif k == 'axis' and r % 2 == 1 and v in ('x', 'z'): v = 'z' if v == 'x' else 'x'
        elif k == 'rotation': v = str((int(v) + 4 * r) % 16)
        elif k == 'shape' and r % 2 == 1 and v in ('north_south', 'east_west'): v = 'east_west' if v == 'north_south' else 'north_south'
        elif k in CW: continue   # 接続は connect() で計算し直す
        out.append(f"{k}={v}")
    return name + ('[' + ','.join(out) + ']' if out else '')


SOLIDISH_PARTS = ('stairs', 'slab', 'fence', 'pane', 'wall', 'door', 'trapdoor', 'chest', 'iron_bars', 'lantern', 'bell', 'campfire', 'pot', 'rod',
                  'chain', 'anvil', 'hopper', 'bed', 'cake', 'head', 'skull', 'scaffold', 'composter', 'grindstone', 'lectern', 'brewing', 'cauldron',
                  'enchanting', 'stonecutter', 'candle', 'button', 'lever', 'carpet', 'pressure', 'sign', 'banner', 'torch', 'rail', 'ladder', 'vine',
                  'amethyst_cluster', 'bud', 'dripstone', 'end_rod', 'leaves', 'barrier', 'heavy_core', 'decorated', 'snow', 'path',
                  'farmland', 'mud', 'soul_sand', 'honey', 'slime', 'cactus', 'fern', 'grass[', 'short_grass', 'tall_grass', 'flower', 'bush',
                  'sapling', 'mushroom[', 'shelf', 'copper_grate', 'bulb', 'lightning')


def is_full(b):
    """柵・板ガラスがつながる「完全なブロック」か（近似）。"""
    n = b.split('[')[0]
    if passable(b) or n == 'minecraft:air': return False
    if n.endswith('_log') or n.endswith('_wood') or n.endswith('_planks') or n.endswith('_bricks') or n.endswith('_block'):
        return not any(k in n for k in ('slab', 'stairs', 'wall', 'fence'))
    return not any(k in n for k in SOLIDISH_PARTS)


class Frame:
    """ローカル座標 (lx, ly, lz) → 世界の座標。正面＝ローカルの +z（r=0 で南、1 で西、2 で北、3 で東）。
    敷地は世界の (x0, z0) を北西の角とする（r が奇数なら幅と奥行きが入れ替わる）。"""

    def __init__(self, kit, x0, y0, z0, w, d, r=0):
        self.k = kit; self.x0, self.y0, self.z0, self.w, self.d, self.r = x0, y0, z0, w, d, r % 4
        self.W, self.D = (w, d) if self.r % 2 == 0 else (d, w)

    def xz(self, lx, lz):
        w, d, r = self.w, self.d, self.r
        if r == 0: return self.x0 + lx, self.z0 + lz
        if r == 1: return self.x0 + (d - 1 - lz), self.z0 + lx
        if r == 2: return self.x0 + (w - 1 - lx), self.z0 + (d - 1 - lz)
        return self.x0 + lz, self.z0 + (w - 1 - lx)

    def at(self, lx, ly, lz):
        x, z = self.xz(lx, lz); return x, self.y0 + ly, z

    def put(self, lx, ly, lz, b, lock=True):
        x, y, z = self.at(lx, ly, lz); self.k.put(x, y, z, rot_state(M(b), self.r), lock)

    def get(self, lx, ly, lz):
        return self.k.cv.get(*self.at(lx, ly, lz))

    def box(self, a, b, c, d_, e, f, blk, lock=True):
        for lx in range(min(a, d_), max(a, d_) + 1):
            for lz in range(min(c, f), max(c, f) + 1):
                x, z = self.xz(lx, lz)
                self.k.col(x, z, self.y0 + min(b, e), self.y0 + max(b, e), rot_state(M(blk), self.r), lock)

    def dir(self, d): return rot_dir(d, self.r)

    def bbox(self):
        return self.x0, self.z0, self.x0 + self.W - 1, self.z0 + self.D - 1


class Kit:
    def __init__(self, cv: Canvas, rng, name):
        self.cv = cv; self.rng = rng; self.name = name
        self.lock = np.zeros(cv.g.shape, bool)          # 建物が書いたセル（あとから自然物で上書きしない）
        self.claimed = np.zeros((N, N), bool)           # 予約済みの敷地（2D）
        self.sites = []                                  # 予約: dict(bbox, kind, name, cat)
        self.windows = []                                # (x, y, z, axis)  axis='x' なら東西に並ぶ壁
        self.doors = []                                  # (x, y, z, facing)
        self.need_clear = set()                          # 通れるべきセル（足と頭）
        self.need_floor = set()                          # 足もとが固体であるべきセル
        self.roofs = []                                  # (x, y, z, block)
        self.posts = set()                               # 意図した1本柱（街灯など）
        self.bridges = []
        self.covers = Counter(); self.buildings = Counter(); self.pois = []   # pois: (x, z, name, size)
        self.errors = []
        self.no_chest = set()                            # チェストを置かない列（扉の前など）

    # ------------------------------------------------------------------ 書き込み
    def put(self, x, y, z, b, lock=True):
        cv = self.cv
        x, y, z = int(x), int(y), int(z)
        if cv.inb(x, z) and cv.y0 <= y <= cv.top:
            cv.g[x + OFF, z + OFF, y - cv.y0] = cv.P(b)
            if lock: self.lock[x + OFF, z + OFF, y - cv.y0] = True

    def col(self, x, z, y1, y2, b, lock=True):
        cv = self.cv
        if not cv.inb(x, z): return
        y1, y2 = max(y1, cv.y0), min(y2, cv.top)
        if y1 > y2: return
        cv.g[x + OFF, z + OFF, y1 - cv.y0:y2 - cv.y0 + 1] = cv.P(b)
        if lock: self.lock[x + OFF, z + OFF, y1 - cv.y0:y2 - cv.y0 + 1] = True

    def box(self, x1, y1, z1, x2, y2, z2, b, lock=True):
        x1, x2 = sorted((int(x1), int(x2))); y1, y2 = sorted((int(y1), int(y2))); z1, z2 = sorted((int(z1), int(z2)))
        cv = self.cv
        x1, z1 = max(x1, -HALF), max(z1, -HALF); x2, z2 = min(x2, HALF), min(z2, HALF); y1, y2 = max(y1, cv.y0), min(y2, cv.top)
        if x1 > x2 or z1 > z2 or y1 > y2: return
        cv.g[x1 + OFF:x2 + OFF + 1, z1 + OFF:z2 + OFF + 1, y1 - cv.y0:y2 - cv.y0 + 1] = cv.P(M(b))
        if lock: self.lock[x1 + OFF:x2 + OFF + 1, z1 + OFF:z2 + OFF + 1, y1 - cv.y0:y2 - cv.y0 + 1] = True

    def soft_put(self, x, y, z, b):
        """自然物・小物：予約済みの敷地と、建物が書いたセルは上書きしない。"""
        cv = self.cv; x, y, z = int(x), int(y), int(z)
        if not cv.inb(x, z) or not (cv.y0 <= y <= cv.top): return False
        if self.claimed[x + OFF, z + OFF] or self.lock[x + OFF, z + OFF, y - cv.y0]: return False
        cv.g[x + OFF, z + OFF, y - cv.y0] = cv.P(M(b)); return True

    def locked(self, x, y, z):
        cv = self.cv
        return cv.inb(x, z) and cv.y0 <= y <= cv.top and bool(self.lock[x + OFF, z + OFF, y - cv.y0])

    # ------------------------------------------------------------------ 敷地
    def free(self, x1, z1, x2, z2, margin=1, edge=8):
        a1, b1, a2, b2 = min(x1, x2) - margin, min(z1, z2) - margin, max(x1, x2) + margin, max(z1, z2) + margin
        if a1 < -PLAY_HALF + edge or b1 < -PLAY_HALF + edge or a2 > PLAY_HALF - edge or b2 > PLAY_HALF - edge: return False
        return not self.claimed[a1 + OFF:a2 + OFF + 1, b1 + OFF:b2 + OFF + 1].any()

    def reserve(self, x1, z1, x2, z2, kind, name='', cat='building', margin=1, edge=8, force=False):
        x1, x2 = sorted((x1, x2)); z1, z2 = sorted((z1, z2))
        if not force and not self.free(x1, z1, x2, z2, margin, edge): return False
        m = max(0, min(margin, 1))   # 周り1マスも予約（木や小物で入口・通路をふさがない）
        self.claimed[max(0, x1 - m + OFF):x2 + m + OFF + 1, max(0, z1 - m + OFF):z2 + m + OFF + 1] = True
        self.sites.append(dict(bbox=(x1, z1, x2, z2), kind=kind, name=name, cat=cat))
        self.cv.claim(x1, z1, x2, z2, kind)
        if cat == 'building': self.buildings[kind] += 1
        elif cat == 'cover': self.covers[kind] += 1
        return True

    def poi(self, x, z, name, size):
        self.pois.append((int(x), int(z), name, size))

    # ------------------------------------------------------------------ 記録つきの部品
    def window(self, f: Frame, lx, ly, lz, axis_local, glass='minecraft:glass_pane'):
        """窓の1マス。axis_local：壁がローカルの x 方向に伸びるなら 'x'。"""
        f.put(lx, ly, lz, glass)
        x, y, z = f.at(lx, ly, lz)
        ax = axis_local if f.r % 2 == 0 else ('z' if axis_local == 'x' else 'x')
        self.windows.append((x, y, z, ax))

    def door(self, f: Frame, lx, ly, lz, facing_local='south', mat='oak', double=False, hinge='left'):
        """扉（下と上）。facing_local は外へ出る向き（ローカル）。前後のマスを通れるべき所として記録する。"""
        # 1.9.307: 扉は置かない（ユーザーの指示）。入口は2マスの開口にする。mat・hinge は互換のため受け取るだけ。
        f.put(lx, ly, lz, 'minecraft:air')
        f.put(lx, ly + 1, lz, 'minecraft:air')
        x, y, z = f.at(lx, ly, lz)
        fw = f.dir(facing_local); dx, dz = {'north': (0, -1), 'south': (0, 1), 'east': (1, 0), 'west': (-1, 0)}[fw]
        self.doors.append((x, y, z, fw))
        for s in (1, -1):
            for h in (0, 1):
                self.need_clear.add((x + dx * s, y + h, z + dz * s))
            self.need_floor.add((x + dx * s, y - 1, z + dz * s))
            self.no_chest.add((x + dx * s, z + dz * s))

    def clear_need(self, x, y, z, h=2):
        for k in range(h): self.need_clear.add((int(x), int(y) + k, int(z)))

    def post(self, x, y, z): self.posts.add((int(x), int(y), int(z)))

    def lamp(self, x, y, z, wall='minecraft:polished_blackstone_wall', light='minecraft:lantern[hanging=false]', h=3):
        """街灯：塀 h 本＋ランタン（柵の1本柱は使わない）。y は地面の上の最初のマス。"""
        for k in range(h): self.put(x, y + k, z, wall); self.post(x, y + k, z)
        self.put(x, y + h, z, light)

    def fence_line(self, pts, y_of, mat='minecraft:oak_fence', h=1, gate_at=()):
        """柵を線で置く（pts は折れ線の頂点）。y_of(x, z) はその列の柵の最下段。gate_at の位置はゲート。"""
        cells = []
        for (ax, az), (bx, bz) in zip(pts, pts[1:]):
            n = max(abs(bx - ax), abs(bz - az))
            for i in range(n + 1):
                x = ax + round((bx - ax) * i / max(1, n)); z = az + round((bz - az) * i / max(1, n))
                if not cells or cells[-1] != (x, z): cells.append((x, z))
        for (x, z) in cells:
            y = y_of(x, z)
            if y is None: continue
            if (x, z) in gate_at:
                ax = 'x' if any((x + d, z) in cells for d in (1, -1)) else 'z'
                self.put(x, y, z, f"{mat}_gate[facing={'south' if ax == 'x' else 'east'},open=false,in_wall=false,powered=false]".replace('_fence_gate', '_fence_gate'))
            else:
                for k in range(h): self.put(x, y + k, z, mat)
        return cells

    # ------------------------------------------------------------------ チェスト
    def chest(self, x, y, z, face='north', rich=False, strict=True):
        """物資のチェスト。真上が空気・前に立てる・隣にチェストなし・扉の前でない、を満たすときだけ置く。"""
        cv = self.cv
        dx, dz = {'north': (0, -1), 'south': (0, 1), 'east': (1, 0), 'west': (-1, 0)}[face]
        if strict:
            if (x, z) in self.no_chest: return False
            if cv.get(x, y, z) not in ('minecraft:air', 'minecraft:cave_air', 'minecraft:short_grass'): return False
            if cv.get(x, y + 1, z) != 'minecraft:air' and not cv.get(x, y + 1, z).startswith('minecraft:cave_air'): return False
            if not cv.solid(x, y - 1, z): return False
            if not (passable(cv.get(x + dx, y, z + dz)) and passable(cv.get(x + dx, y + 1, z + dz)) and cv.solid(x + dx, y - 1, z + dz)): return False
            for ex in range(-1, 2):
                for ez in range(-1, 2):
                    if (ex or ez) and 'chest' in cv.get(x + ex, y, z + ez): return False
            if (x, y, z) in self.need_clear or (x, y + 1, z) in self.need_clear: return False
        self.put(x, y, z, f'minecraft:chest[facing={face},type=single,waterlogged=false]')
        (cv.riches if rich else cv.chests).append((int(x), int(y), int(z)))
        self.need_clear.add((x + dx, y, z + dz)); self.need_clear.add((x + dx, y + 1, z + dz)); self.need_clear.add((x, y + 1, z))
        return True

    # ------------------------------------------------------------------ 接続（柵・板ガラス・鉄格子・塀）
    def connect(self):
        cv = self.cv; g = cv.g; pal = cv.pal
        fam = {}
        for i, b in enumerate(pal):
            n = b.split('[')[0]
            if n.endswith('_pane') or n == 'minecraft:iron_bars': fam[i] = 'pane'
            elif n.endswith('_fence'): fam[i] = 'nfence' if 'nether' in n else 'fence'
            elif n.endswith('_wall') and not any(k in n for k in ('sign', 'banner', 'torch', 'head', 'skull', 'fan')): fam[i] = 'wall'
        if not fam: return
        full = np.array([is_full(b) for b in pal] + [False] * 64)
        gate = np.array(['fence_gate' in b for b in pal] + [False] * 64)
        mask = np.isin(g, np.array(sorted(fam)))
        xs, zs, ys = np.nonzero(mask)
        cache = {}
        for X, Z, Y in zip(xs, zs, ys):
            v = int(g[X, Z, Y]); f = fam[v]; base = pal[v].split('[')[0]
            con = []
            for dx, dz, nm in ((1, 0, 'east'), (-1, 0, 'west'), (0, 1, 'south'), (0, -1, 'north')):
                u, w = X + dx, Z + dz; c = False
                if 0 <= u < g.shape[0] and 0 <= w < g.shape[1]:
                    o = int(g[u, w, Y])
                    if o in fam:
                        fo = fam[o]
                        c = fo == f or (f in ('pane', 'wall') and fo in ('pane', 'wall'))
                    elif o < len(full) and (full[o] or (gate[o] and f in ('fence', 'nfence', 'wall'))): c = True
                con.append((nm, c))
            if f == 'wall':
                above = int(g[X, Z, Y + 1]) if Y + 1 < g.shape[2] else 0
                d = dict(con)
                straight = (d['east'] and d['west'] and not d['north'] and not d['south']) or (d['north'] and d['south'] and not d['east'] and not d['west'])
                st = ','.join(f"{k}={'low' if c else 'none'}" for k, c in con) + f",up={'false' if straight and not above else 'true'}"
            else:
                st = ','.join(f"{k}={'true' if c else 'false'}" for k, c in con)
            key = base + '[' + st + ',waterlogged=false]'
            if key not in cache:
                cache[key] = cv.P(key); fam[cache[key]] = f
            g[X, Z, Y] = cache[key]

    # ------------------------------------------------------------------ 生成後の検査
    def check(self, spawns_min=10, border_continuous=True, start=None, extra_reach=(), need_reach_frac=1.0, void_ok=False, log=print):
        cv = self.cv; E = []
        def st(b):
            m = re.search(r'\[(.*)\]', b); return dict(kv.split('=') for kv in m.group(1).split(',')) if m else {}
        # 窓：板ガラスが残っていて、壁に沿って両側がつながっている
        win_bad = []
        for (x, y, z, ax) in self.windows:
            b = cv.get(x, y, z)
            if 'pane' not in b: win_bad.append((x, y, z, '消えた')); continue
            s = st(b)
            ok = (s.get('east') == 'true' and s.get('west') == 'true') if ax == 'x' else (s.get('north') == 'true' and s.get('south') == 'true')
            if not ok: win_bad.append((x, y, z, '片側だけ'))
        # 入口：2マスとも通れる（1.9.307 から扉なし）
        door_bad = []
        for (x, y, z, fw) in self.doors:
            if not passable(cv.get(x, y, z)) or not passable(cv.get(x, y + 1, z)): door_bad.append((x, y, z))
        # 通れるべき所（扉の前後・階段の上・通路・チェストの前）
        clear_bad = [c for c in self.need_clear if not passable(cv.get(*c)) and 'door' not in cv.get(*c)]
        floor_bad = [c for c in self.need_floor if not cv.solid(*c)]
        # 屋根
        roof_bad = [(x, y, z) for (x, y, z, b) in self.roofs if cv.get(x, y, z).split('[')[0] != b.split('[')[0]]
        # 孤立した柵・鉄格子（意図した柱を除く）、板ガラスの孤立
        iso = []
        for i, b in enumerate(cv.pal):
            n = b.split('[')[0]
            if not (n.endswith('_fence') or n.endswith('_pane') or n == 'minecraft:iron_bars'): continue
            s = st(b)
            if any(s.get(k) == 'true' for k in CW): continue
            for X, Z, Y in zip(*np.nonzero(cv.g == i)):
                p = (int(X) - OFF, int(Y) + cv.y0, int(Z) - OFF)
                if p in self.posts: continue
                # 上下に柵が続く柱（はしごの代わりの支柱など）は柱として扱う
                if 'fence' in n and ('fence' in cv.get(p[0], p[1] - 1, p[2]) or 'fence' in cv.get(p[0], p[1] + 1, p[2])): continue
                iso.append(p)
        # 敷地の重なり
        ov = 0; ovl = []
        S = [s['bbox'] for s in self.sites]
        for i in range(len(S)):
            a = S[i]
            for j in range(i + 1, len(S)):
                b = S[j]
                if a[0] <= b[2] and b[0] <= a[2] and a[1] <= b[3] and b[1] <= a[3]:
                    ov += 1; ovl.append((self.sites[i]['kind'], a, self.sites[j]['kind'], b))
        # チェスト
        allc = cv.chests + cv.riches
        dup = len(allc) - len(set(allc))
        chest_bad = []
        for (x, y, z) in allc:
            b = cv.get(x, y, z)
            if 'chest' not in b or 'type=single' not in b: chest_bad.append((x, y, z, '箱がない')); continue
            if cv.get(x, y + 1, z) not in ('minecraft:air', 'minecraft:cave_air'): chest_bad.append((x, y, z, '上がふさがる')); continue
            face = st(b).get('facing', 'north'); dx, dz = {'north': (0, -1), 'south': (0, 1), 'east': (1, 0), 'west': (-1, 0)}[face]
            if not (passable(cv.get(x + dx, y, z + dz)) and passable(cv.get(x + dx, y + 1, z + dz)) and cv.solid(x + dx, y - 1, z + dz)):
                chest_bad.append((x, y, z, '前に立てない')); continue
            for ex in range(-1, 2):
                for ez in range(-1, 2):
                    if (ex or ez) and 'chest' in cv.get(x + ex, y, z + ez): chest_bad.append((x, y, z, '隣にチェスト'))
        # 登録されていないチェスト（見た目がチェストなのに一覧にない）
        reg = set(allc); unreg = []
        for i, b in enumerate(cv.pal):
            if b.split('[')[0] in ('minecraft:chest', 'minecraft:trapped_chest'):
                for X, Z, Y in zip(*np.nonzero(cv.g == i)):
                    p = (int(X) - OFF, int(Y) + cv.y0, int(Z) - OFF)
                    if p not in reg: unreg.append(p)
        # 開始地点
        sp_bad = []
        for (x, y, z) in cv.spawns:
            why = None
            if not cv.solid(x, y - 1, z): why = '足もと'
            elif not (passable(cv.get(x, y, z)) and passable(cv.get(x, y + 1, z)) and passable(cv.get(x, y + 2, z))): why = '頭上'
            elif max(abs(x), abs(z)) > PLAY_HALF - 14: why = '端に近い'
            else:
                for ex in range(-2, 3):
                    for ez in range(-2, 3):
                        for ey in range(-1, 3):
                            b = cv.get(x + ex, y + ey, z + ez)
                            if any(k in b for k in ('lava', 'fire', 'magma', 'cactus', 'campfire', 'sweet_berry', 'powder_snow', 'wither_rose')): why = '危険なブロック'
                if why is None and not void_ok:
                    for ex in range(-3, 4):
                        for ez in range(-3, 4):
                            if cv.top_y(x + ex, z + ez, y + 1) is None or cv.top_y(x + ex, z + ez, y + 1) < y - 6: why = '崖・奈落の直近'
                elif why is None:
                    for ex in range(-2, 3):
                        for ez in range(-2, 3):
                            t = cv.top_y(x + ex, z + ez, y + 1)
                            if t is None or t < y - 4: why = '奈落の直近'
            if why: sp_bad.append((x, y, z, why))
        sp = cv.spawns; mind = min((math.hypot(a[0] - b[0], a[2] - b[2]) for i, a in enumerate(sp) for b in sp[i + 1:]), default=0)
        # 境界の隙間（連続した地形のマップ：生成範囲のすべての列に地面）
        gaps = []
        if border_continuous:
            col_has = (cv.g != 0).any(axis=2)
            for (X, Z) in zip(*np.nonzero(~col_has)):
                gaps.append((int(X) - OFF, int(Z) - OFF))
        # 歩いて届くか
        rep_v, bad_c, un_c, un_s = mk.validate(cv, self.name, start=start or (0, 0), log=lambda *_: None, strict=True)
        un_extra = []
        rep = dict(map=self.name, buildings=sum(self.buildings.values()), buildings_by_kind=dict(self.buildings), covers=sum(self.covers.values()),
                   covers_by_kind=dict(self.covers), pois=dict(Counter(p[3] for p in self.pois)), chests=len(cv.chests), riches=len(cv.riches),
                   chests_registered=len(set(allc)), chests_unregistered=len(unreg), chests_duplicate=dup, chests_bad=len(chest_bad),
                   chests_unreached=len(un_c), spawns=len(sp), spawns_bad=len(sp_bad), spawns_unreached=len(un_s), spawn_min_dist=round(mind, 1),
                   windows=len(self.windows), windows_bad=len(win_bad), doors=len(self.doors), doors_bad=len(door_bad), passages=len(self.need_clear),
                   passages_blocked=len(clear_bad), floors_missing=len(floor_bad), roofs_bad=len(roof_bad), fences_isolated=len(iso),
                   overlaps=ov, border_gaps=len(gaps), bridges=len(self.bridges), bridges_bad=sum(1 for b in self.bridges if b.get('bad')),
                   ores=len(cv.ores), walk_cells=rep_v['walk_cells'])
        details = dict(overlaps=ovl[:20], windows=win_bad[:20], doors=door_bad[:20], passages=sorted(clear_bad)[:30], floors=sorted(floor_bad)[:20], roofs=roof_bad[:20],
                       fences=iso[:30], chests=chest_bad[:20], unregistered=unreg[:20], spawns=sp_bad[:20], gaps=gaps[:20],
                       unreached_chests=un_c[:20], unreached_spawns=un_s[:20], bridges=[b for b in self.bridges if b.get('bad')][:10])
        fatal = []
        for k in ('windows_bad', 'doors_bad', 'passages_blocked', 'floors_missing', 'roofs_bad', 'fences_isolated', 'overlaps', 'border_gaps',
                  'chests_unregistered', 'chests_duplicate', 'chests_bad', 'chests_unreached', 'spawns_bad', 'spawns_unreached', 'bridges_bad'):
            if rep[k]: fatal.append(k)
        if rep['spawns'] < spawns_min: fatal.append('spawns<%d' % spawns_min)
        rep['fatal'] = fatal
        log(json.dumps(rep, ensure_ascii=False))
        if fatal: log('DETAILS ' + json.dumps({k: v for k, v in details.items() if v}, ensure_ascii=False, default=str)[:4000])
        return rep, details

    # ------------------------------------------------------------------ 開始地点
    def pick_spawns(self, cands, n=18, min_sep=28, center_avoid=45, edge=16):
        """候補から、互いに離れた n か所を選ぶ（最遠点の順。中央と端を避ける）。"""
        C = [c for c in cands if math.hypot(c[0], c[2]) >= center_avoid and max(abs(c[0]), abs(c[2])) <= PLAY_HALF - edge]
        if not C: return []
        C.sort(key=lambda c: -math.hypot(c[0], c[2]))
        out = [C[int(self.rng.integers(0, max(1, len(C) // 6)))]]
        while len(out) < n:
            best, bd = None, -1
            for c in C:
                d = min(math.hypot(c[0] - o[0], c[2] - o[2]) for o in out)
                if d > bd: best, bd = c, d
            if bd < min_sep: break
            out.append(best)
        return out

    def spawn_ok(self, x, y, z, void_ok=False):
        cv = self.cv
        if not (cv.solid(x, y - 1, z) and all(cv.get(x, y + k, z) in ('minecraft:air', 'minecraft:cave_air', 'minecraft:short_grass') for k in range(3))): return False
        for ex in range(-3, 4):
            for ez in range(-3, 4):
                for ey in range(-1, 3):
                    b = cv.get(x + ex, y + ey, z + ez)
                    if any(k in b for k in ('lava', 'fire', 'magma', 'cactus', 'campfire', 'sweet_berry', 'powder_snow', 'wither_rose')): return False
                t = cv.top_y(x + ex, z + ez, y + 1)
                if t is None or t < y - (4 if void_ok else 6): return False
        # 周りに2方向以上へ歩き出せる
        free = 0
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if all(passable(cv.get(x + dx * s, y, z + dz * s)) and passable(cv.get(x + dx * s, y + 1, z + dz * s)) for s in (1, 2, 3)): free += 1
        return free >= 2


# ====================================================================== 汎用の建物
class Pal:
    """建物の材料。"""
    def __init__(self, **kw):
        d = dict(found='minecraft:cobblestone', floor='minecraft:oak_planks', wall='minecraft:white_terracotta', pillar='minecraft:stripped_oak_log',
                 band='minecraft:stripped_oak_log', roof='minecraft:dark_oak_stairs', roof_full='minecraft:dark_oak_planks', roof_slab='minecraft:dark_oak_slab',
                 door='oak', glass='minecraft:glass_pane', trim='minecraft:spruce_trapdoor', ceil=None, light='minecraft:lantern[hanging=true]',
                 stair='minecraft:oak_stairs', rail='minecraft:oak_fence', carpet='minecraft:red_carpet', flat='minecraft:smooth_stone')
        d.update({k: M(v) if isinstance(v, str) and k not in ('door',) else v for k, v in kw.items()})
        self.__dict__.update(d)


def roof_gable(kit, f, w, d, y, P, overhang=1, along='x'):
    """切妻屋根（ローカル）。along='x' なら棟が x 方向。壁の上端 y の上から始める。妻壁は壁の材料で閉じ、窓を1つ。"""
    span = d if along == 'x' else w
    half = (span + 1) // 2
    for k in range(half + 1):
        yy = y + k
        lo, hi = k - overhang, span - 1 - k + overhang
        if lo > hi: break
        rng_ = range(-overhang, (w if along == 'x' else d) + overhang)
        for a in rng_:
            if along == 'x':
                if lo == hi:
                    f.put(a, yy, lo, P.roof_slab); kit.roofs.append((*f.at(a, yy, lo), P.roof_slab))
                else:
                    f.put(a, yy, lo, P.roof + '[facing=south,half=bottom,shape=straight]'); f.put(a, yy, hi, P.roof + '[facing=north,half=bottom,shape=straight]')
                    kit.roofs.append((*f.at(a, yy, lo), P.roof)); kit.roofs.append((*f.at(a, yy, hi), P.roof))
                    if 0 <= a < w and hi - lo >= 2:
                        if a in (0, w - 1):
                            f.box(a, yy, lo + 1, a, yy, hi - 1, P.wall)
                        else:
                            f.box(a, yy, lo + 1, a, yy, hi - 1, 'minecraft:air')
            else:
                if lo == hi:
                    f.put(lo, yy, a, P.roof_slab); kit.roofs.append((*f.at(lo, yy, a), P.roof_slab))
                else:
                    f.put(lo, yy, a, P.roof + '[facing=east,half=bottom,shape=straight]'); f.put(hi, yy, a, P.roof + '[facing=west,half=bottom,shape=straight]')
                    kit.roofs.append((*f.at(lo, yy, a), P.roof)); kit.roofs.append((*f.at(hi, yy, a), P.roof))
                    if 0 <= a < d and hi - lo >= 2:
                        f.box(lo + 1, yy, a, hi - 1, yy, a, P.wall if a in (0, d - 1) else 'minecraft:air')
    # 妻壁の丸窓
    if along == 'x' and d >= 7:
        for a in (0, w - 1):
            f.put(a, y + 1, d // 2, P.wall)
    elif along == 'z' and w >= 7:
        for a in (0, d - 1):
            f.put(w // 2, y + 1, a, P.wall)


def roof_hip(kit, f, w, d, y, P, overhang=1):
    """寄棟（四方から段々に）。"""
    k = 0
    while True:
        x1, z1, x2, z2 = k - overhang, k - overhang, w - 1 - k + overhang, d - 1 - k + overhang
        if x1 > x2 or z1 > z2: break
        yy = y + k
        if x2 - x1 <= 1 or z2 - z1 <= 1:
            f.box(x1, yy, z1, x2, yy, z2, P.roof_slab)
            for a in range(x1, x2 + 1):
                for b in range(z1, z2 + 1): kit.roofs.append((*f.at(a, yy, b), P.roof_slab))
            break
        for a in range(x1, x2 + 1):
            f.put(a, yy, z1, P.roof + '[facing=south,half=bottom,shape=straight]'); f.put(a, yy, z2, P.roof + '[facing=north,half=bottom,shape=straight]')
        for b in range(z1 + 1, z2):
            f.put(x1, yy, b, P.roof + '[facing=east,half=bottom,shape=straight]'); f.put(x2, yy, b, P.roof + '[facing=west,half=bottom,shape=straight]')
        for (a, b, fc) in ((x1, z1, 'south'), (x2, z1, 'south'), (x1, z2, 'north'), (x2, z2, 'north')):
            f.put(a, yy, b, P.roof + f'[facing={fc},half=bottom,shape=' + ('outer_left' if (a == x1) == (fc == 'south') else 'outer_right') + ']')
        if x2 - x1 >= 2 and z2 - z1 >= 2: f.box(x1 + 1, yy, z1 + 1, x2 - 1, yy, z2 - 1, P.roof_full if k > 0 else 'minecraft:air')
        if k == 0 and x2 - x1 >= 2: f.box(max(0, x1 + 1), yy, max(0, z1 + 1), min(w - 1, x2 - 1), yy, min(d - 1, z2 - 1), P.ceil or P.floor)
        for a in range(x1, x2 + 1):
            kit.roofs.append((*f.at(a, yy, z1), P.roof)); kit.roofs.append((*f.at(a, yy, z2), P.roof))
        k += 1


def building(kit, x0, z0, w, d, r, y, P, floors=1, fh=4, roof='gable', name='', kind='house', interior='house', chests=1, rich=False,
             back_door=None, win_step=3, cat='building', margin=1, deco=True, furn=None, roof_access=False, open_ground=False, edge=8,
             found_depth=8, reserve=True, side_doors=True):
    """汎用の建物。壁は y+1〜、床は y（各階 y+k*fh）。正面中央に扉（ローカル z=d-1）。
    窓は各階の 2..fh-2 段目に2マス以上の高さで、角・扉・階段・間仕切りの列を避けて置く。
    階段は奥の壁沿い（ローカル z=1,2）に折り返しで置き、上の段の頭上を空ける。成功すれば Frame を返す。"""
    f = Frame(kit, x0, y, z0, w, d, r)
    if roof not in ('flat', 'terrace'): roof_access = False   # 屋上へ出られるのは平屋根だけ
    bx1, bz1, bx2, bz2 = f.bbox()
    if reserve and not kit.reserve(bx1 - 1, bz1 - 1, bx2 + 1, bz2 + 1, kind, name, cat, margin, edge): return None
    H = floors * fh
    # 基礎（地面まで）と中の空間
    f.box(0, -found_depth, 0, w - 1, -1, d - 1, P.found)
    f.box(0, 0, 0, w - 1, 0, d - 1, P.floor)
    f.box(0, 1, 0, w - 1, H + 1, d - 1, 'minecraft:air')
    # 壁
    for lx in range(w):
        for lz in (0, d - 1):
            f.box(lx, 1, lz, lx, H, lz, P.wall)
    for lz in range(d):
        for lx in (0, w - 1):
            f.box(lx, 1, lz, lx, H, lz, P.wall)
    for (lx, lz) in ((0, 0), (w - 1, 0), (0, d - 1), (w - 1, d - 1)):
        f.box(lx, 1, lz, lx, H, lz, P.pillar)
    for k in range(1, floors + 1):
        yy = k * fh
        f.box(1, yy, 1, w - 2, yy, d - 2, P.floor)
        for lx in range(w):
            for lz in (0, d - 1): f.put(lx, yy, lz, P.band)
        for lz in range(d):
            for lx in (0, w - 1): f.put(lx, yy, lz, P.band)
    # 階段（折り返し、x=2..）。1.9.311：内装が広い建物（幅12以上・奥行き11以上）は2マス幅（行き z=1,2・帰り z=3,4）、ほかは1マス幅（z=1・z=2）
    stair_cells = set(); run = fh
    sx = 2
    has_stairs = (floors > 1 or roof_access) and w >= run + 5 and d >= 6
    wide_st = has_stairs and w >= 12 and d >= 11
    RA, RB = ((1, 2), (3, 4)) if wide_st else ((1,), (2,))
    nruns = floors - 1 + (1 if roof_access else 0)
    stair_marks = []
    if has_stairs:
        for k in range(nruns):
            yb = k * fh
            rows, other = (RA, RB) if k % 2 == 0 else (RB, RA)
            asc = 1 if k % 2 == 0 else -1
            cols = list(range(sx, sx + run)) if asc == 1 else list(range(sx + run - 1, sx - 1, -1))
            fc = 'east' if asc == 1 else 'west'
            for row in rows:
                # 段 i は高さ yb+1+i（最後の段は上の階の床の高さ）。上の段の頭上は上の階の床に穴を空ける
                for i, cx in enumerate(cols):
                    if i < run - 1: f.put(cx, yb + fh, row, 'minecraft:air')
                for i, cx in enumerate(cols):
                    f.put(cx, yb + 1 + i, row, P.stair + f'[facing={fc},half=bottom,shape=straight]')
                    if i > 0: f.box(cx, yb + 1, row, cx, yb + i, row, P.floor)
                    f.box(cx, yb + 2 + i, row, cx, yb + 3 + i, row, 'minecraft:air')
                    for h in (1, 2): kit.need_clear.add(f.at(cx, yb + 1 + i + h, row))
                    stair_cells.add((cx, row))
                land = cols[-1] + asc
                kit.clear_need(*f.at(land, yb + fh + 1, row))
                start = cols[0] - asc
                kit.clear_need(*f.at(start, yb + 1, row))
                for r_ in rows + other: stair_cells |= {(land, r_), (start, r_)}
            for cx in range(sx - 1, sx + run + 1):
                for r_ in other: stair_cells.add((cx, r_))
            stair_marks.append((cols[0] - asc, yb, rows[0]))
    # 扉
    dx = w // 2
    # 扉
    dx = w // 2
    # 1.9.311：正面の入口は幅に応じて1〜3マス（幅9以上は2マス、15以上は3マス）
    ew = 1 if w < 9 else 2 if w < 15 else 3
    front = [dx + i - (ew - 1) // 2 for i in range(ew)]
    door_cols = set(front)
    for c in front:
        kit.door(f, c, 1, d - 1, 'south', P.door)
        f.put(c, 3, d - 1, P.band) if fh > 3 else None
    if open_ground:
        for a in range(1, w - 1, 1):
            pass
    bd = back_door if back_door is not None else (w >= 9 or d >= 9)
    if bd:
        bxl = w - 3 if (w - 3, 1) not in stair_cells and (w - 3, 2) not in stair_cells else 2
        if (bxl, 1) not in stair_cells:
            kit.door(f, bxl, 1, 0, 'north', P.door); door_cols.add(('b', bxl))
            if w >= 13 and (bxl - 1, 1) not in stair_cells and bxl - 1 >= 2:   # 広い建物の裏口は2マス
                kit.door(f, bxl - 1, 1, 0, 'north', P.door); door_cols.add(('b', bxl - 1))
        else: bd = False
    # 1.9.311：横の入口（幅・奥行き9以上は片側、どちらか13以上なら両側。奥行き13以上は2マス）。階段の列は避ける
    side = []
    if side_doors and w >= 9 and d >= 9:
        sides = (0, w - 1) if (w >= 13 or d >= 13) else ((w - 1,) if has_stairs else (0,))
        lzc = d // 2 + (1 if has_stairs else 0)
        sw = 2 if d >= 13 else 1
        for lx_ in sides:
            inner = 1 if lx_ == 0 else w - 2
            zs_ = [lzc + i for i in range(sw)]
            if any((inner, z_) in stair_cells or z_ >= d - 2 or z_ <= 2 for z_ in zs_): continue
            for z_ in zs_:
                kit.door(f, lx_, 1, z_, 'west' if lx_ == 0 else 'east', P.door)
                f.put(lx_, 3, z_, P.band) if fh > 3 else None
                side.append((lx_, z_))
    # 窓
    def wall_windows(axis, lz_or_lx, length, skip):
        for k in range(floors):
            yb = k * fh
            rows = list(range(yb + 2, yb + fh)) if fh >= 4 else [yb + 2]
            rows = rows[:max(1, fh - 2)]
            for a in range(2, length - 2):
                if (a - 2) % win_step == win_step - 1: continue
                if a in skip(k): continue
                for yy in rows:
                    if axis == 'x': kit.window(f, a, yy, lz_or_lx, 'x', P.glass)
                    else: kit.window(f, lz_or_lx, yy, a, 'z', P.glass)
    def skip_front(k): return set(range(min(front) - 1, max(front) + 2)) if k == 0 else set()
    def skip_back(k):
        s = set()
        if k == 0 and bd: s |= {bxl - 2, bxl - 1, bxl, bxl + 1}
        if has_stairs: s |= set(range(sx - 1, sx + run + 1))
        return s
    def skip_side(k):
        s = set()
        if has_stairs: s |= ({1, 2, 3, 4, 5} if wide_st else {1, 2, 3})
        if k == 0:
            for (_, z_) in side: s |= {z_ - 1, z_, z_ + 1}
        return s
    wall_windows('x', d - 1, w, skip_front)
    wall_windows('x', 0, w, skip_back)
    wall_windows('z', 0, d, skip_side if True else (lambda k: set()))
    wall_windows('z', w - 1, d, skip_side)
    # 屋根
    if roof == 'gable':
        roof_gable(kit, f, w, d, H + 1, P, 1, 'x' if w >= d else 'z')
    elif roof == 'hip':
        roof_hip(kit, f, w, d, H + 1, P, 1)
    elif roof in ('flat', 'terrace'):
        # 平屋根は最上階の天井（高さ H）がそのまま屋根。縁に腰壁（屋上へは terrace の階段で誰でも上がれる）
        for lx in range(w):
            for lz in range(d):
                if f.get(lx, H, lz) != 'minecraft:air' or not (1 <= lx <= w - 2 and 1 <= lz <= d - 2): f.put(lx, H, lz, P.flat)
        for lx in range(w):
            for lz in (0, d - 1): f.put(lx, H + 1, lz, P.band); kit.roofs.append((*f.at(lx, H + 1, lz), P.band))
        for lz in range(d):
            for lx in (0, w - 1): f.put(lx, H + 1, lz, P.band)
    # 照明と家具
    light_and_furnish(kit, f, w, d, floors, fh, P, stair_cells, door_cols, bd, interior, furn)
    # チェスト（1階と最上階に分ける）
    placed = 0; tries = 0
    want = chests
    floors_for = [0] if floors == 1 else [0, floors - 1]
    cand = []
    for k in floors_for:
        yb = k * fh
        for lx in range(1, w - 1):
            for lz in range(1, d - 1):
                if not (lx in (1, w - 2) or lz in (1, d - 2)): continue
                if (lx, lz) in stair_cells: continue
                if lz == d - 2 and min(front) - 1 <= lx <= max(front) + 1: continue
                if any(abs(lz - z_) <= 1 and abs(lx - (1 if sx_ == 0 else w - 2)) == 0 for (sx_, z_) in side): continue
                if bd and lz == 1 and abs(lx - bxl) <= 1: continue
                face = 'south' if lz == 1 else 'north' if lz == d - 2 else 'east' if lx == 1 else 'west'
                cand.append((k, lx, lz, face))
    kit.rng.shuffle(cand)
    for (k, lx, lz, face) in cand:
        if placed >= want: break
        x, yy, z = f.at(lx, k * fh + 1, lz)
        if kit.chest(x, yy, z, f.dir(face), rich=rich and placed == 0): placed += 1
    # 玄関前の踏み段と通路
    for c in front:
        fxw, fyw, fzw = f.at(c, 0, d)
        kit.need_floor.add((fxw, fyw, fzw))
        f.put(c, 0, d, P.found); f.box(c, 1, d, c, 3, d, 'minecraft:air')
        kit.no_chest.add((fxw, fzw))
    if bd:
        for c in [b_ for (t_, b_) in [dc for dc in door_cols if isinstance(dc, tuple)]]:
            f.put(c, 0, -1, P.found); f.box(c, 1, -1, c, 3, -1, 'minecraft:air')
    for (lx_, z_) in side:
        ox = -1 if lx_ == 0 else w
        f.put(ox, 0, z_, P.found); f.box(ox, 1, z_, ox, 3, z_, 'minecraft:air')
    # 1.9.311：階段の上り口の天井に明かり（階段の場所をわかりやすく）
    for (lx_, yb_, row_) in stair_marks:
        if 0 < lx_ < w - 1 and f.get(lx_, yb_ + fh - 1, row_) == 'minecraft:air' and f.get(lx_, yb_ + fh, row_) != 'minecraft:air' and fh >= 4:
            f.put(lx_, yb_ + fh - 1, row_, P.light)
    return f


FURN = {
    'house': [('minecraft:crafting_table', 1), ('minecraft:furnace[facing=F]', 1), ('minecraft:barrel[facing=up]', 1), ('BED', 1), ('minecraft:bookshelf', 2),
              ('minecraft:flower_pot', 0), ('TABLE', 1), ('minecraft:composter', 1)],
    'office': [('minecraft:lectern[facing=F]', 1), ('TABLE', 1), ('minecraft:bookshelf', 2), ('minecraft:barrel[facing=up]', 1), ('minecraft:chiseled_bookshelf[facing=F]', 1)],
    'shop': [('SHELF', 1), ('minecraft:barrel[facing=up]', 1), ('TABLE', 1), ('minecraft:smoker[facing=F]', 1)],
    'hall': [('minecraft:barrel[facing=up]', 1), ('TABLE', 1), ('minecraft:anvil[facing=F]', 1), ('minecraft:grindstone[face=floor,facing=F]', 1)],
    'factory': [('minecraft:blast_furnace[facing=F]', 1), ('minecraft:barrel[facing=up]', 1), ('minecraft:smithing_table', 1), ('minecraft:anvil[facing=F]', 1),
                ('minecraft:hopper', 1), ('minecraft:cauldron', 1)],
    'lab': [('minecraft:brewing_stand', 1), ('minecraft:lectern[facing=F]', 1), ('minecraft:enchanting_table', 1), ('minecraft:bookshelf', 2), ('TABLE', 1)],
}


def light_and_furnish(kit, f, w, d, floors, fh, P, stair_cells, door_cols, bd, interior, furn=None):
    dx = w // 2
    items = furn or FURN.get(interior, FURN['house'])
    for k in range(floors):
        yb = k * fh
        # 天井の照明（真ん中の列、階段の上は避ける）
        for lx in range(2, w - 2, 4):
            lz = d // 2
            if (lx, lz) not in stair_cells and f.get(lx, yb + fh, lz) != 'minecraft:air':
                f.put(lx, yb + fh - 1, lz, P.light)
        if interior == 'none': continue
        # 壁際（窓の列は高さ1の家具だけ）
        slots = []
        for lx in range(2, w - 2):
            for lz in (1, d - 2):
                slots.append((lx, lz, 'south' if lz == 1 else 'north'))
        for lz in range(2, d - 2):
            for lx in (1, w - 2):
                slots.append((lx, lz, 'east' if lx == 1 else 'west'))
        kit.rng.shuffle(slots)
        used = 0; limit = max(2, (w + d) // 4)
        for (lx, lz, face) in slots:
            if used >= limit: break
            if (lx, lz) in stair_cells: continue
            if k == 0 and lz == d - 2 and any(abs(lx - c) <= 1 for c in door_cols if isinstance(c, int)): continue
            if k == 0 and bd and lz == 1 and abs(lx - (w - 3)) <= 1: continue
            if k == 0 and bd and lz == 1 and abs(lx - 2) <= 1: continue
            if f.get(lx, yb + 1, lz) != 'minecraft:air' or f.get(lx, yb, lz) == 'minecraft:air': continue
            x, y, z = f.at(lx, yb + 1, lz)
            if (x, y, z) in kit.need_clear or (x, y + 1, z) in kit.need_clear: continue
            # 隣のマスに同じ高さの家具が2つ並びすぎない・通路（内側）を残す
            item, tall = items[int(kit.rng.integers(0, len(items)))]
            inner = {'south': (0, 1), 'north': (0, -1), 'east': (1, 0), 'west': (-1, 0)}[face]
            if f.get(lx + inner[0], yb + 1, lz + inner[1]) != 'minecraft:air': continue
            win_here = 'pane' in f.get(lx - inner[0], yb + 2, lz - inner[1])
            if tall == 2 and win_here: tall, item = 1, 'minecraft:barrel[facing=up]'
            if item == 'BED':
                continue
            if item == 'TABLE':
                f.put(lx, yb + 1, lz, 'minecraft:spruce_fence'); f.put(lx, yb + 2, lz, 'minecraft:spruce_pressure_plate')
                kit.post(*f.at(lx, yb + 1, lz))
            elif item == 'SHELF':
                f.put(lx, yb + 1, lz, 'minecraft:barrel[facing=up]'); f.put(lx, yb + 2, lz, 'minecraft:flower_pot') if not win_here else None
            else:
                it = item.replace('=F', '=' + face)
                f.put(lx, yb + 1, lz, it)
                if tall == 2: f.put(lx, yb + 2, lz, it)
            # 家具の前は通れるように
            kit.clear_need(*f.at(lx + inner[0], yb + 1, lz + inner[1]))
            used += 1
        # 床の敷物（真ん中）
        if interior in ('house', 'office') and w >= 7 and d >= 7:
            for lx in range(3, w - 3):
                for lz in range(3, d - 3):
                    if (lx, lz) not in stair_cells and f.get(lx, yb + 1, lz) == 'minecraft:air' and f.get(lx, yb, lz) != 'minecraft:air':
                        f.put(lx, yb + 1, lz, P.carpet)


# ====================================================================== 橋
def edge_point(land, ax, az, bx, bz):
    """land[x+OFF, z+OFF]（島の上面の真偽）で、A から B へ進んで最後に陸だったマス（外周）。"""
    n = int(max(abs(bx - ax), abs(bz - az))); last = None
    for i in range(n + 1):
        x = int(round(ax + (bx - ax) * i / max(1, n))); z = int(round(az + (bz - az) * i / max(1, n)))
        if 0 <= x + OFF < N and 0 <= z + OFF < N and land[x + OFF, z + OFF]: last = (x, z)
        elif last is not None: return last
    return last


def line4(a, b):
    """a→b の4方向につながったマスの列。"""
    (x0, z0), (x1, z1) = a, b
    out = [(x0, z0)]; x, z = x0, z0
    dx, dz = abs(x1 - x0), abs(z1 - z0); sx = 1 if x1 > x0 else -1; sz = 1 if z1 > z0 else -1
    err = dx - dz
    while (x, z) != (x1, z1):
        e2 = 2 * err
        if e2 > -dz and (e2 >= dx or abs(e2 + dz) <= abs(e2 - dx)) and x != x1:
            err -= dz; x += sx
        elif z != z1:
            err += dx; z += sz
        else:
            err -= dz; x += sx
        out.append((x, z))
    return out


BRIDGE_STYLES = {
    'wood': ('minecraft:spruce_planks', 'minecraft:spruce_fence', 'minecraft:stripped_spruce_log', 'minecraft:spruce_stairs'),
    'stone': ('minecraft:stone_bricks', 'minecraft:stone_brick_wall', 'minecraft:chiseled_stone_bricks', 'minecraft:stone_brick_stairs'),
    'iron': ('minecraft:polished_blackstone_bricks', 'minecraft:iron_bars', 'minecraft:polished_basalt', 'minecraft:polished_blackstone_brick_stairs'),
    'rope': ('minecraft:oak_planks', 'minecraft:oak_fence', 'minecraft:stripped_oak_log', 'minecraft:oak_stairs'),
    'end': ('minecraft:purpur_block', 'minecraft:end_stone_brick_wall', 'minecraft:purpur_pillar', 'minecraft:purpur_stairs'),
    'copper': ('minecraft:waxed_cut_copper', 'minecraft:iron_bars', 'minecraft:waxed_copper_block', 'minecraft:waxed_cut_copper_stairs'),
    'nether': ('minecraft:nether_bricks', 'minecraft:nether_brick_fence', 'minecraft:red_nether_bricks', 'minecraft:nether_brick_stairs'),
    'deep': ('minecraft:polished_deepslate', 'minecraft:deepslate_tile_wall', 'minecraft:deepslate_tiles', 'minecraft:polished_deepslate_stairs'),
}


def bridge_plan(landA, landB, ca, cb, top, kit, width, max_slope, offsets):
    ax, az = ca; bx, bz = cb
    L = math.hypot(bx - ax, bz - az); ux, uz = (bx - ax) / L, (bz - az) / L; px, pz = -uz, ux
    major_x = abs(bx - ax) >= abs(bz - az)
    cv = kit.cv; hw = width // 2
    best = None
    for off in offsets:
        sa = (ax + px * off, az + pz * off); sb = (bx + px * off, bz + pz * off)
        ea = edge_point(landA, sa[0], sa[1], sb[0], sb[1]); eb = edge_point(landB, sb[0], sb[1], sa[0], sa[1])
        if not ea or not eb or ea == eb: continue
        ya, yb = top(*ea), top(*eb)
        if ya is None or yb is None: continue
        cen = line4(ea, eb); n = len(cen) - 1
        if n < 3 or n > 90: continue
        if abs(ya - yb) > max(1, n * max_slope): continue
        okend = True
        for (ex, ez), ey in ((ea, ya), (eb, yb)):
            cnt = 0
            for dx in range(-1, 2):
                for dz in range(-1, 2):
                    t = top(ex + dx, ez + dz)
                    if t is None: continue
                    if abs(t - ey) > 1: okend = False
                    cnt += 1
            if cnt < 5 or kit.claimed[ex + OFF, ez + OFF]: okend = False
        if not okend: continue
        clash = 0
        for i, (x, z) in enumerate(cen):
            y = int(round(ya + (yb - ya) * i / n))
            if i <= 1 or i >= n - 1: continue
            for wv in range(-hw - 1, hw + 2):
                cx, cz = (x, z + wv) if major_x else (x + wv, z)
                if landA[cx + OFF, cz + OFF] or landB[cx + OFF, cz + OFF]: continue
                if kit.claimed[cx + OFF, cz + OFF]: clash += 1; continue
                for h in range(-1, 4):
                    if cv.get(cx, y + h, cz) not in ('minecraft:air', 'minecraft:cave_air'): clash += 1
        if clash: continue
        score = abs(ya - yb) * 2 + n + abs(off) * 0.4
        if best is None or score < best[0]: best = (score, ea, eb, ya, yb, cen, major_x, off)
    return best


def bridge_between(kit, landA, landB, ca, cb, top, width=3, style='wood', max_slope=0.3, offsets=(0, 3, -3, 6, -6, 9, -9, 12, -12)):
    """島 A と島 B を外周の接続地点どうしで結ぶ（中心どうしは結ばない）。
    landA/landB：それぞれの上面のマスク、top(x,z)：上面のブロックの y（橋板はこの高さに置き、上に立つ）。
    1) 中心どうしの線を左右にずらしながら、両側の外周の点を求める 2) 端の足場（3×3 が ±1 で平ら・敷地でない）
    3) 間の経路（4方向につながる列）が空中か（ほかの島・建物と衝突しない、頭上3マス）4) 本体・段差は階段・手すり・支え 5) 端を検査。"""
    best = bridge_plan(landA, landB, ca, cb, top, kit, width, max_slope, offsets)
    if best is None: return None
    _, ea, eb, ya, yb, cen, major_x, off = best
    deck, rail, postb, stair = BRIDGE_STYLES[style]
    cv = kit.cv; hw = width // 2; n = len(cen) - 1
    ys = [int(round(ya + (yb - ya) * i / n)) for i in range(n + 1)]
    deck_set = {}
    for i, (x, z) in enumerate(cen):
        for wv in range(-hw, hw + 1):
            c = (x, z + wv) if major_x else (x + wv, z)
            if c not in deck_set or ys[i] > deck_set[c]: deck_set[c] = ys[i]
    # 進む向き（主軸）
    fwd = ('east' if eb[0] > ea[0] else 'west') if major_x else ('south' if eb[1] > ea[1] else 'north')
    back = {'east': 'west', 'west': 'east', 'south': 'north', 'north': 'south'}[fwd]
    for (cx, cz), y in deck_set.items():
        kit.put(cx, y, cz, deck)
        for h in (1, 2, 3):
            if cv.get(cx, y + h, cz) != 'minecraft:air': kit.put(cx, y + h, cz, 'minecraft:air')
    # 段差は階段で上り下りできるようにする（1マスの段差を跳ばずに歩ける）
    for i in range(n):
        if ys[i + 1] == ys[i] + 1:
            x, z = cen[i]
            for wv in range(-hw, hw + 1):
                c = (x, z + wv) if major_x else (x + wv, z)
                if deck_set.get(c) == ys[i]: kit.put(c[0], ys[i] + 1, c[1], f"{stair}[facing={fwd},half=bottom,shape=straight]")
        elif ys[i + 1] == ys[i] - 1:
            x, z = cen[i + 1]
            for wv in range(-hw, hw + 1):
                c = (x, z + wv) if major_x else (x + wv, z)
                if deck_set.get(c) == ys[i + 1]: kit.put(c[0], ys[i + 1] + 1, c[1], f"{stair}[facing={back},half=bottom,shape=straight]")
    for (cx, cz), y in deck_set.items():
        b = cv.get(cx, y + 1, cz)
        base = y + 1 if 'stairs' in b else y
        kit.need_clear.add((cx, base + 1, cz)); kit.need_clear.add((cx, base + 2, cz))
    # 手すり：両側の線（島の上・橋板の上には置かない）。つながらずに1本になる所は柱（記録）にする
    rails = []
    for i, (x, z) in enumerate(cen):
        if i == 0 or i == n: continue
        for side in (-hw - 1, hw + 1):
            c = (x, z + side) if major_x else (x + side, z)
            if c in deck_set or landA[c[0] + OFF, c[1] + OFF] or landB[c[0] + OFF, c[1] + OFF]: continue
            rails.append((c, ys[i]))
    rail_set = {}
    for c, y in rails: rail_set[c] = max(y, rail_set.get(c, y))
    for (cx, cz), y in rail_set.items():
        kit.put(cx, y, cz, postb if 'log' in postb or 'pillar' in postb or 'basalt' in postb else deck)
        kit.put(cx, y + 1, cz, rail)
    for (cx, cz), y in rail_set.items():
        nb = sum(1 for d in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (cx + d[0], cz + d[1]) in rail_set and rail_set[(cx + d[0], cz + d[1])] == y)
        if nb == 0:
            kit.put(cx, y + 1, cz, postb); kit.put(cx, y + 2, cz, 'minecraft:lantern[hanging=false]')
    # 端の柱と明かり
    for (ex, ez), ey in ((ea, ya), (eb, yb)):
        for side in (-hw - 1, hw + 1):
            c = (ex, ez + side) if major_x else (ex + side, ez)
            if c in deck_set: continue
            t = top(*c)
            if t is not None and abs(t - ey) <= 1 and not kit.claimed[c[0] + OFF, c[1] + OFF] and passable(cv.get(c[0], t + 1, c[1])):
                kit.put(c[0], t + 1, c[1], postb); kit.put(c[0], t + 2, c[1], 'minecraft:lantern[hanging=false]')
    # 支え（下へ鎖）
    for i in range(4, n - 3, 6):
        x, z = cen[i]
        for side in (-hw - 1, hw + 1):
            c = (x, z + side) if major_x else (x + side, z)
            if c not in rail_set: continue
            for h in range(1, 6):
                if cv.get(c[0], ys[i] - h, c[1]) == 'minecraft:air': kit.put(c[0], ys[i] - h, c[1], 'minecraft:iron_chain[axis=y]')
                else: break
    bad = []
    for (ex, ez), ey in ((ea, ya), (eb, yb)):
        b1 = cv.get(ex, ey + 1, ez)   # 着地点の段差の階段（橋の端の上り下り）は歩けるので可
        if not ((passable(b1) or b1.split('[')[0].endswith('_stairs')) and passable(cv.get(ex, ey + 2, ez)) and passable(cv.get(ex, ey + 3, ez) if not passable(b1) else 'minecraft:air')): bad.append(('着地点がふさがる', ex, ez))
        if not cv.solid(ex, ey, ez): bad.append(('着地点に床がない', ex, ez))
    intr = sum(1 for c in deck_set if landA[c[0] + OFF, c[1] + OFF] or landB[c[0] + OFF, c[1] + OFF])
    rec = dict(a=ea, b=eb, ya=ya, yb=yb, length=n, width=width, style=style, intrusion=intr, bad=bad or None)
    if intr > width * 4: rec['bad'] = (rec['bad'] or []) + [('島へ入り込みすぎ', intr)]
    kit.bridges.append(rec)
    return rec


# ====================================================================== 斜め上からの描画（生成データからの再構成。ゲームの画面ではない）
def render_iso(cv, x1, z1, x2, z2, path, s=6, ymin=None, ymax=None, cut=None):
    """(x1,z1)-(x2,z2) を南東の上から見た図。cut を与えるとその高さより上を描かない（断面）。"""
    from PIL import Image, ImageDraw
    ymin = cv.y0 if ymin is None else ymin; ymax = cv.top if ymax is None else ymax
    if cut is not None: ymax = min(ymax, cut)
    W = (x2 - x1 + z2 - z1 + 4) * s; Hh = (x2 - x1 + z2 - z1) * s // 2 + (ymax - ymin + 4) * s
    img = Image.new('RGB', (W, Hh), (28, 30, 38)); dr = ImageDraw.Draw(img)
    sub = cv.g[x1 + OFF:x2 + OFF + 1, z1 + OFF:z2 + OFF + 1, ymin - cv.y0:ymax - cv.y0 + 1]
    pas = np.array([b == 'minecraft:air' or b == 'minecraft:cave_air' for b in cv.pal])
    cols = {}
    def col(v):
        if v not in cols:
            b = cv.pal[v]; c = mk.color_of(b)
            n = b.split('[')[0]
            if 'glass' in n: c = (170, 210, 235)
            if 'door' in n: c = (120, 80, 40)
            if 'lantern' in n or 'torch' in n or 'lamp' in n or 'froglight' in n or 'shroomlight' in n: c = (255, 220, 120)
            if 'chest' in n: c = (230, 170, 40)
            if 'water' in n: c = (60, 100, 200)
            cols[v] = c
        return cols[v]
    nx, nz, ny = sub.shape
    order = sorted(((i, k, j) for i in range(nx) for k in range(nz) for j in range(ny) if sub[i, k, j] and not pas[sub[i, k, j]]), key=lambda t: (t[0] + t[1], t[2]))
    ox = (nz + 2) * s
    for (i, k, j) in order:
        v = sub[i, k, j]
        up = j + 1 < ny and sub[i, k, j + 1] and not pas[sub[i, k, j + 1]]
        e = i + 1 < nx and sub[i + 1, k, j] and not pas[sub[i + 1, k, j]]
        so = k + 1 < nz and sub[i, k + 1, j] and not pas[sub[i, k + 1, j]]
        if up and e and so: continue
        c = col(v)
        px = ox + (i - k) * s; py = (i + k) * s // 2 + (ny - j) * s
        top = [(px, py), (px + s, py + s // 2), (px, py + s), (px - s, py + s // 2)]
        if not up: dr.polygon(top, fill=c)
        if not so: dr.polygon([(px - s, py + s // 2), (px, py + s), (px, py + 2 * s), (px - s, py + s + s // 2)], fill=tuple(int(a * .72) for a in c))
        if not e: dr.polygon([(px, py + s), (px + s, py + s // 2), (px + s, py + s + s // 2), (px, py + 2 * s)], fill=tuple(int(a * .55) for a in c))
    img.save(path)
