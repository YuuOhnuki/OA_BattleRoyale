#!/usr/bin/env python3
"""OA Battle Royale 1.9.305: 建物・自然物の部品（mapkit.Canvas に描く）。地上マップ（build_map_br.py）で使う。

方針：
- 外観だけでなく中に入れる（床・階段/はしご・家具・明かり）。
- 入口は2つ以上（大きな建物）。窓・扉の位置で射線を作る。
- 平らな屋根の最上部に一方的に有利な足場を作らない（切妻・円錐屋根。見張り台は誰でも登れるはしご付き）。
"""
import math
import numpy as np
from mapkit import Canvas, HALF, OFF, passable

DIRS = {'n': (0, -1), 's': (0, 1), 'e': (1, 0), 'w': (-1, 0)}
OPP = {'north': 'south', 'south': 'north', 'east': 'west', 'west': 'east'}
FACE = {'n': 'north', 's': 'south', 'e': 'east', 'w': 'west'}


def M(b): return b if b.startswith('minecraft:') else 'minecraft:' + b


class Builder:
    def __init__(self, cv: Canvas, H, rng):
        self.cv = cv; self.H = H; self.rng = rng

    # ---------------------------------------------------------------- 地面
    def h(self, x, z):
        x = max(-HALF, min(HALF, int(x))); z = max(-HALF, min(HALF, int(z)))
        return int(self.H[x + OFF, z + OFF])

    def level(self, x1, z1, x2, z2, y, fill='minecraft:dirt', top='minecraft:grass_block', margin=2, keep_top=False):
        """敷地を y にならす（下は埋め、上は削る）。まわり margin は斜面でなじませる。"""
        cv = self.cv
        x1, x2 = sorted((x1, x2)); z1, z2 = sorted((z1, z2))
        for x in range(x1 - margin, x2 + margin + 1):
            for z in range(z1 - margin, z2 + margin + 1):
                if not cv.inb(x, z): continue
                d = max(x1 - x, x - x2, z1 - z, z - z2, 0)
                h0 = self.h(x, z)
                t = y if d == 0 else int(round(y + (h0 - y) * (d / (margin + 1))))
                if t == h0 and d > 0: continue
                if t > h0:
                    cv.box(x, h0 + 1, z, x, t - 1, z, fill)
                    cv.put(x, t, z, top if not keep_top else cv.get(x, h0, z))
                elif t < h0:
                    tb = cv.get(x, h0, z)
                    cv.box(x, t + 1, z, x, h0 + 6, z, 'minecraft:air')
                    cv.put(x, t, z, top if d == 0 or 'grass' in tb or 'snow' in tb else tb)
                    if 'water' in cv.get(x, t, z): pass
                self.H[x + OFF, z + OFF] = t

    def surface(self, x, z): return self.cv.get(x, self.h(x, z), z)

    # ---------------------------------------------------------------- 接続（板ガラス・柵・塀）
    def connect(self):
        cv = self.cv; g = cv.g; pal = cv.pal
        fam = {}
        for i, b in enumerate(pal):
            n = b.split('[')[0]
            if n.endswith('_pane') or n == 'minecraft:iron_bars': fam[i] = 'pane'
            elif n.endswith('_fence'): fam[i] = 'nfence' if 'nether' in n else 'fence'
            elif n.endswith('_wall') and 'sign' not in n and 'banner' not in n and 'torch' not in n: fam[i] = 'wall'
        if not fam: return
        ids = np.array(sorted(fam))
        mask = np.isin(g, ids)
        xs, zs, ys = np.nonzero(mask)
        full = np.ones(len(pal), bool)
        for i, b in enumerate(pal):
            n = b.split('[')[0]
            if passable(b) or any(k in n for k in ('stairs', 'slab', 'fence', 'pane', 'wall', 'door', 'trapdoor', 'chest', 'leaves', 'iron_bars', 'lantern', 'bell', 'campfire', 'pot', 'rod', 'chain', 'anvil', 'hopper', 'bed', 'cake', 'head', 'skull', 'scaffold', 'composter', 'barrel_')):
                full[i] = False
        full[0] = False
        cache = {}
        for X, Z, Y in zip(xs, zs, ys):
            v = int(g[X, Z, Y]); f = fam[v]; base = pal[v].split('[')[0]
            con = []
            for dx, dz, nm in ((1, 0, 'east'), (-1, 0, 'west'), (0, 1, 'south'), (0, -1, 'north')):
                u, w = X + dx, Z + dz
                c = False
                if 0 <= u < g.shape[0] and 0 <= w < g.shape[1]:
                    o = int(g[u, w, Y])
                    if o in fam:
                        fo = fam[o]
                        c = fo == f or (f in ('pane', 'wall') and fo in ('pane', 'wall')) or (f == 'fence' and 'fence_gate' in pal[o])
                    elif full[o] or 'fence_gate' in pal[o]: c = True
                con.append((nm, c))
            if f == 'wall':
                above = int(g[X, Z, Y + 1]) if Y + 1 < g.shape[2] else 0
                d = dict(con); straight = (d['east'] and d['west'] and not d['north'] and not d['south']) or (d['north'] and d['south'] and not d['east'] and not d['west'])
                st = ','.join(f"{k}={'low' if c else 'none'}" for k, c in con) + f",up={'false' if straight and not above else 'true'}"
            else:
                st = ','.join(f"{k}={'true' if c else 'false'}" for k, c in con)
            key = base + '[' + st + ']'
            if key not in cache:
                cache[key] = cv.P(key); fam[cache[key]] = f
                if cache[key] >= len(full): full = np.append(full, False)
            g[X, Z, Y] = cache[key]

    # ---------------------------------------------------------------- 小物
    def lantern_post(self, x, z, y=None, mat='minecraft:spruce_fence'):
        y = self.h(x, z) if y is None else y
        self.cv.box(x, y + 1, z, x, y + 3, z, mat); self.cv.put(x, y + 4, z, 'minecraft:lantern[hanging=false]')

    def barrel_stack(self, x, z, y=None, n=None):
        cv = self.cv; y = self.h(x, z) if y is None else y; r = self.rng
        n = n or int(r.integers(2, 5))
        for i in range(n):
            dx, dz = [(0, 0), (1, 0), (0, 1), (1, 1), (-1, 0)][i]
            b = ['minecraft:barrel[facing=up]', 'minecraft:oak_planks', 'minecraft:spruce_planks', 'minecraft:hay_block[axis=y]', 'minecraft:barrel[facing=north]'][int(r.integers(0, 5))]
            hh = 1 + (1 if i == 0 and r.random() < 0.5 else 0)
            for k in range(hh): cv.put(x + dx, self.h(x + dx, z + dz) + 1 + k, z + dz, b)

    def boulder(self, x, z, r=2.5, mats=('stone', 'andesite', 'cobblestone', 'mossy_cobblestone')):
        cv = self.cv; rng = self.rng; y0 = self.h(x, z)
        R = int(math.ceil(r)) + 1
        for a in range(-R, R + 1):
            for c in range(-R, R + 1):
                for b in range(-1, R + 1):
                    d = math.sqrt(a * a + (b * 1.4) ** 2 + c * c) + rng.random() * 0.8
                    if d <= r: cv.put(x + a, y0 + b, z + c, M(mats[int(rng.integers(0, len(mats)))]))

    def bush(self, x, z, kind='minecraft:oak_leaves[persistent=true]'):
        cv = self.cv; y = self.h(x, z)
        cv.put(x, y + 1, z, kind)
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if self.rng.random() < 0.6 and passable(cv.get(x + dx, y + 1, z + dz)) and abs(self.h(x + dx, z + dz) - y) <= 1: cv.put(x + dx, self.h(x + dx, z + dz) + 1, z + dz, kind)

    def fallen_log(self, x, z, L=6, axis='x', log='minecraft:oak_log'):
        cv = self.cv
        for i in range(L):
            a, c = (x + i, z) if axis == 'x' else (x, z + i)
            y = self.h(a, c)
            cv.put(a, y + 1, c, f"{log}[axis={axis}]")
            if self.rng.random() < 0.3: cv.put(a, y + 2, c, 'minecraft:moss_carpet')

    def broken_wall(self, x, z, L=7, axis='x', mats=('cobblestone', 'mossy_cobblestone', 'stone_bricks', 'cracked_stone_bricks')):
        cv = self.cv
        for i in range(L):
            a, c = (x + i, z) if axis == 'x' else (x, z + i)
            y = self.h(a, c); hh = 1 + int(self.rng.integers(0, 3)) if 0 < i < L - 1 else 2
            for k in range(hh): cv.put(a, y + 1 + k, c, M(mats[int(self.rng.integers(0, len(mats)))]))

    def cart(self, x, z, axis='x'):
        cv = self.cv; y = self.h(x, z)
        if axis == 'x':
            cv.box(x, y + 1, z, x + 2, y + 1, z + 1, 'minecraft:spruce_slab[type=top]')
            for (a, c) in ((x, z - 1), (x + 2, z - 1), (x, z + 2), (x + 2, z + 2)): cv.put(a, y + 1, c, 'minecraft:dark_oak_trapdoor[facing=north,half=bottom,open=true]' if c < z else 'minecraft:dark_oak_trapdoor[facing=south,half=bottom,open=true]')
            cv.put(x + 1, y + 2, z, 'minecraft:hay_block[axis=x]'); cv.put(x + 3, y + 1, z, 'minecraft:spruce_fence')
        else:
            cv.box(x, y + 1, z, x + 1, y + 1, z + 2, 'minecraft:spruce_slab[type=top]')
            cv.put(x, y + 2, z + 1, 'minecraft:barrel[facing=up]'); cv.put(x, y + 1, z + 3, 'minecraft:spruce_fence')

    def tent(self, x, z, color='white', face='s'):
        cv = self.cv; y = self.h(x, z)
        self.level(x - 2, z - 2, x + 2, z + 2, y, margin=1)
        for i in range(-2, 3):
            cv.put(x - 2, y + 1, z + i, f'minecraft:{color}_wool'); cv.put(x + 2, y + 1, z + i, f'minecraft:{color}_wool')
            cv.put(x - 1, y + 2, z + i, f'minecraft:{color}_wool'); cv.put(x + 1, y + 2, z + i, f'minecraft:{color}_wool')
            cv.put(x, y + 3, z + i, f'minecraft:{color}_wool')
            cv.put(x - 1, y + 1, z + i, 'minecraft:air'); cv.put(x + 1, y + 1, z + i, 'minecraft:air'); cv.put(x, y + 1, z + i, 'minecraft:air'); cv.put(x, y + 2, z + i, 'minecraft:air')
        cv.put(x, y, z - 2, 'minecraft:white_carpet') if False else None

    # ---------------------------------------------------------------- 木
    def tree(self, x, z, kind='oak', hgt=None):
        cv = self.cv; rng = self.rng; y = self.h(x, z)
        top = cv.get(x, y, z)
        if not any(k in top for k in ('grass', 'dirt', 'podzol', 'moss', 'snow')): return False
        if not passable(cv.get(x, y + 1, z)): return False
        L = {'oak': ('oak_log', 'oak_leaves'), 'birch': ('birch_log', 'birch_leaves'), 'spruce': ('spruce_log', 'spruce_leaves'),
             'dark': ('dark_oak_log', 'dark_oak_leaves'), 'cherry': ('cherry_log', 'cherry_leaves'), 'azalea': ('oak_log', 'azalea_leaves')}[kind]
        log, lv = 'minecraft:' + L[0], f"minecraft:{L[1]}[persistent=true]"
        if kind == 'spruce':
            hh = hgt or int(rng.integers(7, 12))
            for k in range(1, hh + 1): cv.put(x, y + k, z, log)
            for k in range(3, hh + 2):
                rad = max(0, int((hh + 2 - k) * 0.45)) if (k % 2 == 0 or k > hh - 1) else max(0, int((hh + 2 - k) * 0.3))
                for a in range(-rad, rad + 1):
                    for c in range(-rad, rad + 1):
                        if abs(a) + abs(c) <= rad + (0 if rad < 2 else 1) and (a or c) and passable(cv.get(x + a, y + k, z + c)): cv.put(x + a, y + k, z + c, lv)
            cv.put(x, y + hh + 1, z, lv); cv.put(x, y + hh + 2, z, lv)
            return True
        if kind == 'dark':
            hh = hgt or int(rng.integers(6, 9))
            for k in range(1, hh + 1):
                for a in (0, 1):
                    for c in (0, 1): cv.put(x + a, y + k, z + c, log)
            for k in range(hh - 2, hh + 3):
                rad = 4 if k < hh + 1 else 2
                for a in range(-rad, rad + 2):
                    for c in range(-rad, rad + 2):
                        if (a - 0.5) ** 2 + (c - 0.5) ** 2 <= (rad + 0.3) ** 2 and passable(cv.get(x + a, y + k, z + c)) and rng.random() < 0.92: cv.put(x + a, y + k, z + c, lv)
            return True
        hh = hgt or int(rng.integers(5, 8))
        for k in range(1, hh + 1): cv.put(x, y + k, z, log)
        rad = 2 if kind != 'cherry' else 3
        for k in range(hh - 2, hh + 2):
            r = rad if k < hh else rad - 1
            for a in range(-r, r + 1):
                for c in range(-r, r + 1):
                    if a * a + c * c <= r * r + 1 and passable(cv.get(x + a, y + k, z + c)) and (rng.random() < 0.88 or (abs(a) < r and abs(c) < r)):
                        cv.put(x + a, y + k, z + c, lv)
        cv.put(x, y + hh + 2, z, lv)
        return True

    def big_oak(self, x, z):
        cv = self.cv; rng = self.rng; y = self.h(x, z); hh = int(rng.integers(10, 14))
        for k in range(1, hh + 1):
            for (a, c) in ((0, 0), (1, 0), (0, 1), (1, 1)): cv.put(x + a, y + k, z + c, 'minecraft:oak_log')
        for (a, c) in ((-1, 0), (2, 1), (0, 2), (1, -1)): cv.put(x + a, y + 1, z + c, 'minecraft:oak_log')
        for _ in range(5):
            ang = rng.random() * 6.28; L = int(rng.integers(3, 6)); by = y + hh - int(rng.integers(0, 4))
            for i in range(1, L + 1):
                cv.put(x + round(math.cos(ang) * i), by + i // 2, z + round(math.sin(ang) * i), 'minecraft:oak_log')
            cx, cz, cy = x + round(math.cos(ang) * L), z + round(math.sin(ang) * L), by + L // 2
            for a in range(-3, 4):
                for c in range(-3, 4):
                    for b in range(-1, 3):
                        if a * a + c * c + b * b * 2 <= 10 and passable(cv.get(cx + a, cy + b, cz + c)): cv.put(cx + a, cy + b, cz + c, 'minecraft:oak_leaves[persistent=true]')
        for a in range(-3, 5):
            for c in range(-3, 5):
                for b in range(0, 4):
                    if (a - .5) ** 2 + (c - .5) ** 2 + (b * 1.6) ** 2 <= 16 and passable(cv.get(x + a, y + hh + b, z + c)): cv.put(x + a, y + hh + b, z + c, 'minecraft:oak_leaves[persistent=true]')

    # ---------------------------------------------------------------- 家（木組み）
    def house(self, x1, z1, x2, z2, door='s', floors=2, style='timber', chest=True, rich=False, ruined=0.0, roof=True, y=None, second_door=True, ground='minecraft:grass_block', fillb='minecraft:dirt'):
        """x1..x2, z1..z2 の外壁。door=扉の向き（n/s/e/w）。ruined>0 は壁の欠け・屋根なし（廃屋）。"""
        cv = self.cv; rng = self.rng
        x1, x2 = sorted((x1, x2)); z1, z2 = sorted((z1, z2))
        if y is None:
            hs = [self.h(a, b) for a in (x1, x2, (x1 + x2) // 2) for b in (z1, z2, (z1 + z2) // 2)]
            y = int(round(np.median(hs)))
        self.level(x1 - 1, z1 - 1, x2 + 1, z2 + 1, y, margin=2, top=ground, fill=fillb)
        S = {
            'timber': dict(frame='dark_oak_log', fill='white_terracotta', fill2='stripped_birch_wood', base='cobblestone', floor='spruce_planks', roof='dark_oak', gable='dark_oak_planks'),
            'stone': dict(frame='stone_bricks', fill='stone_bricks', fill2='cracked_stone_bricks', base='polished_andesite', floor='oak_planks', roof='deepslate_tile', gable='deepslate_tiles'),
            'farm': dict(frame='stripped_spruce_log', fill='spruce_planks', fill2='oak_planks', base='cobblestone', floor='oak_planks', roof='spruce', gable='spruce_planks'),
            'barn': dict(frame='dark_oak_log', fill='red_terracotta', fill2='red_terracotta', base='cobblestone', floor='spruce_planks', roof='dark_oak', gable='dark_oak_planks'),
            'burnt': dict(frame='stripped_dark_oak_log', fill='blackstone', fill2='cobblestone', base='cobbled_deepslate', floor='dark_oak_planks', roof='dark_oak', gable='dark_oak_planks'),
            'snow': dict(frame='spruce_log', fill='spruce_planks', fill2='stripped_spruce_wood', base='cobblestone', floor='spruce_planks', roof='spruce', gable='spruce_planks'),
            'nether': dict(frame='red_nether_bricks', fill='nether_bricks', fill2='cracked_nether_bricks', base='blackstone', floor='crimson_planks', roof='nether_brick', gable='nether_bricks'),
            'blackstone': dict(frame='polished_blackstone', fill='polished_blackstone_bricks', fill2='cracked_polished_blackstone_bricks', base='blackstone', floor='crimson_planks', roof='polished_blackstone_brick', gable='polished_blackstone_bricks'),
            'crimson': dict(frame='crimson_stem', fill='crimson_planks', fill2='stripped_crimson_hyphae', base='blackstone', floor='crimson_planks', roof='crimson', gable='crimson_planks'),
            'warped': dict(frame='warped_stem', fill='warped_planks', fill2='stripped_warped_hyphae', base='blackstone', floor='warped_planks', roof='warped', gable='warped_planks'),
            'end': dict(frame='purpur_pillar', fill='end_stone_bricks', fill2='purpur_block', base='end_stone', floor='purpur_block', roof='purpur', gable='purpur_block'),
            'deep': dict(frame='polished_deepslate', fill='deepslate_bricks', fill2='cracked_deepslate_bricks', base='cobbled_deepslate', floor='dark_oak_planks', roof='deepslate_brick', gable='deepslate_bricks'),
        }[style]
        Wh = 4 * floors
        # 基礎と床
        cv.box(x1, y - 2, z1, x2, y, z2, M(S['base']))
        cv.box(x1 + 1, y, z1 + 1, x2 - 1, y, z2 - 1, M(S['floor']))
        cv.box(x1 + 1, y + 1, z1 + 1, x2 - 1, y + Wh + 8, z2 - 1, 'minecraft:air')
        for xx in range(x1, x2 + 1):
            for zz in range(z1, z2 + 1):
                if xx not in (x1, x2) and zz not in (z1, z2): continue
                corner = xx in (x1, x2) and zz in (z1, z2)
                for yy in range(y + 1, y + Wh + 1):
                    beam = (yy - y) % 4 == 0
                    if corner: b = S['frame'] if 'log' in S['frame'] or 'wood' in S['frame'] else S['frame']
                    elif beam: b = S['frame'] if 'log' not in S['frame'] else S['frame'] + ('[axis=x]' if zz in (z1, z2) else '[axis=z]')
                    else: b = S['fill'] if rng.random() > 0.12 else S['fill2']
                    if ruined and not corner and rng.random() < ruined * (0.4 + (yy - y) / Wh): b = 'air'
                    cv.put(xx, yy, zz, M(b))
                # 窓
        def windows(axis, fixed, a, b):
            for k in range(a + 2, b - 1, 3):
                for f in range(floors):
                    yy = y + 2 + 4 * f
                    pos = (k, fixed) if axis == 'x' else (fixed, k)
                    if cv.get(pos[0], yy, pos[1]) != 'minecraft:air':
                        cv.put(pos[0], yy, pos[1], 'minecraft:glass_pane'); cv.put(pos[0], yy + 1, pos[1], 'minecraft:glass_pane' if f == 0 or floors == 1 else M(S['fill']))
        windows('x', z1, x1, x2); windows('x', z2, x1, x2); windows('z', x1, z1, z2); windows('z', x2, z1, z2)
        # 扉（向き door と、大きければ反対側にも）
        doors = [door] + ([{'n': 's', 's': 'n', 'e': 'w', 'w': 'e'}[door]] if second_door and (x2 - x1 >= 6 or z2 - z1 >= 6) else [])
        dpos = []
        for d in doors:
            if d in 'ns':
                zz = z1 if d == 'n' else z2; xx = (x1 + x2) // 2
            else:
                xx = x1 if d == 'w' else x2; zz = (z1 + z2) // 2
            cv.put(xx, y + 1, zz, 'minecraft:air'); cv.put(xx, y + 2, zz, 'minecraft:air')
            dx, dz = DIRS[d]
            cv.put(xx + dx, y + 4, zz + dz, 'minecraft:lantern[hanging=true]') if not ruined else None
            cv.put(xx + dx, y + 3, zz + dz, M(S['gable'].replace('planks', 'slab').replace('tiles', 'tile_slab')) + '[type=top]') if not ruined and 'planks' in S['gable'] else None
            # 扉の前は通れるように
            for k in (1, 2):
                if self.h(xx + dx * k, zz + dz * k) > y: self.level(xx + dx * k, zz + dz * k, xx + dx * k, zz + dz * k, y, margin=0)
                cv.box(xx + dx * k, y + 1, zz + dz * k, xx + dx * k, y + 2, zz + dz * k, 'minecraft:air')
            dpos.append((xx, zz))
        # 2階の床とはしご
        lad = None
        for f in range(1, floors):
            fy = y + 4 * f
            cv.box(x1 + 1, fy, z1 + 1, x2 - 1, fy, z2 - 1, M(S['floor']))
            lx, lz = x1 + 1, z2 - 2 if door != 's' else z1 + 2
            if any(abs(lx - a) + abs(lz - b) <= 1 for a, b in dpos): lx = x2 - 1
            cv.box(lx, y + 1 + 4 * (f - 1), lz, lx, fy + 1, lz, 'minecraft:ladder[facing=east]' if lx == x1 + 1 else 'minecraft:ladder[facing=west]')
            cv.put(lx, fy, lz, 'minecraft:ladder[facing=east]' if lx == x1 + 1 else 'minecraft:ladder[facing=west]')
            lad = (lx, lz)
        # 家具（壁ぞい、扉・はしごの前はあける）
        spots = []
        for f in range(floors):
            fy = y + 4 * f + 1
            for xx in range(x1 + 1, x2):
                for zz in (z1 + 1, z2 - 1): spots.append((xx, fy, zz))
            for zz in range(z1 + 2, z2 - 1):
                for xx in (x1 + 1, x2 - 1): spots.append((xx, fy, zz))
        rng.shuffle(spots)
        def blocked(xx, zz):
            if any(abs(xx - a) + abs(zz - b) <= 1 for a, b in dpos): return True
            if lad and abs(xx - lad[0]) + abs(zz - lad[1]) <= 1: return True
            return False
        placed_chest = not chest
        furn = ['minecraft:bookshelf', 'minecraft:barrel[facing=up]', 'minecraft:crafting_table', 'minecraft:furnace[facing=north]', 'minecraft:smoker[facing=north]',
                'minecraft:spruce_stairs[facing=north]', 'minecraft:flower_pot', 'minecraft:loom', 'minecraft:composter', 'minecraft:cartography_table']
        n_f = 0
        for (xx, fy, zz) in spots:
            if blocked(xx, zz) or cv.get(xx, fy, zz) != 'minecraft:air' or cv.get(xx, fy - 1, zz) == 'minecraft:air': continue
            face = 'south' if zz == z1 + 1 else 'north' if zz == z2 - 1 else 'east' if xx == x1 + 1 else 'west'
            if not placed_chest and not ruined or (not placed_chest and rng.random() < 0.5):
                cv.chest(xx, fy, zz, face, rich=rich); placed_chest = True; continue
            if n_f >= (x2 - x1 + z2 - z1) // 2 * floors: break
            if rng.random() < 0.45:
                b = furn[int(rng.integers(0, len(furn)))].replace('facing=north', f'facing={face}')
                if ruined and rng.random() < 0.5: b = 'minecraft:cobweb' if rng.random() < 0.3 else 'minecraft:moss_carpet'
                cv.put(xx, fy, zz, b); n_f += 1
                if 'bookshelf' in b and rng.random() < 0.5: cv.put(xx, fy + 1, zz, 'minecraft:bookshelf')
        if not placed_chest:
            for (xx, fy, zz) in spots:
                if not blocked(xx, zz) and cv.get(xx, fy, zz) in ('minecraft:air', 'minecraft:moss_carpet', 'minecraft:cobweb'):
                    cv.chest(xx, fy, zz, 'south' if zz == z1 + 1 else 'north' if zz == z2 - 1 else 'east' if xx == x1 + 1 else 'west', rich=rich); break
        # 中央の机と明かり
        cx, cz = (x1 + x2) // 2, (z1 + z2) // 2
        if not ruined:
            for f in range(floors):
                fy = y + 4 * f
                cv.put(cx, fy + 3, cz, 'minecraft:lantern[hanging=true]') if f < floors - 1 or not roof else None
        # 屋根
        if roof and not ruined:
            self.gable_roof(x1, z1, x2, z2, y + Wh, S['roof'], S['gable'])
        elif ruined:
            cv.box(x1 + 1, y + Wh + 1, z1 + 1, x2 - 1, y + Wh + 1, z2 - 1, 'minecraft:air')
            for _ in range(int((x2 - x1) * (z2 - z1) * 0.08)):
                a, b = int(rng.integers(x1 + 1, x2)), int(rng.integers(z1 + 1, z2))
                if not blocked(a, b) and cv.get(a, y + 1, b) == 'minecraft:air' and rng.random() < 0.5: cv.put(a, y + 1, b, ['minecraft:cobblestone', 'minecraft:moss_carpet', 'minecraft:dark_oak_slab[type=bottom]', 'minecraft:short_grass'][int(rng.integers(0, 4))])
        self.cv.claim(x1 - 1, z1 - 1, x2 + 1, z2 + 1, 'house')
        return y

    def gable_roof(self, x1, z1, x2, z2, ty, mat, gable):
        cv = self.cv
        st = f"minecraft:{mat}_stairs"; sl = f"minecraft:{mat}_slab"; full = M(gable)
        if mat == 'deepslate_tile': st, sl = 'minecraft:deepslate_tile_stairs', 'minecraft:deepslate_tile_slab'
        if mat == 'purpur': full = 'minecraft:purpur_block'
        alongx = (x2 - x1) >= (z2 - z1)
        if alongx:
            W = z2 - z1; a, b = z1 - 1, z2 + 1; i = 0
            while a <= b:
                yy = ty + 1 + i
                for xx in range(x1 - 1, x2 + 2):
                    if a == b: cv.put(xx, yy, a, sl + '[type=bottom]')
                    else:
                        cv.put(xx, yy, a, st + '[facing=south,half=bottom]'); cv.put(xx, yy, b, st + '[facing=north,half=bottom]')
                    if xx in (x1, x2) and a + 1 <= b - 1: cv.box(xx, yy, a + 1, xx, yy, b - 1, full)
                # 天井の下の三角（妻壁）に窓
                a += 1; b -= 1; i += 1
            mid = (z1 + z2) // 2
            for xx in (x1, x2):
                if cv.get(xx, ty + 2, mid) == full: cv.put(xx, ty + 2, mid, 'minecraft:glass_pane')
        else:
            a, b = x1 - 1, x2 + 1; i = 0
            while a <= b:
                yy = ty + 1 + i
                for zz in range(z1 - 1, z2 + 2):
                    if a == b: cv.put(a, yy, zz, sl + '[type=bottom]')
                    else:
                        cv.put(a, yy, zz, st + '[facing=east,half=bottom]'); cv.put(b, yy, zz, st + '[facing=west,half=bottom]')
                    if zz in (z1, z2) and a + 1 <= b - 1: cv.box(a + 1, yy, zz, b - 1, yy, zz, full)
                a += 1; b -= 1; i += 1
            mid = (x1 + x2) // 2
            for zz in (z1, z2):
                if cv.get(mid, ty + 2, zz) == full: cv.put(mid, ty + 2, zz, 'minecraft:glass_pane')
        # 屋根裏の床（最上階の天井）
        cv.box(x1 + 1, ty, z1 + 1, x2 - 1, ty, z2 - 1, M(gable))
        cv.put((x1 + x2) // 2, ty - 1, (z1 + z2) // 2, 'minecraft:lantern[hanging=true]')

    # ---------------------------------------------------------------- 円塔
    def round_tower(self, cx, cz, r, hgt, y=None, wall='stone_bricks', wall2='mossy_stone_bricks', top='crenel', roof='deepslate_tile', door='s', chest_top=True, rich=False, floors_every=5, ground='minecraft:grass_block', fillb='minecraft:dirt', floor='minecraft:spruce_planks'):
        cv = self.cv; rng = self.rng
        y = self.h(cx, cz) if y is None else y
        self.level(cx - r - 1, cz - r - 1, cx + r + 1, cz + r + 1, y, margin=2, top=ground, fill=fillb)
        for a in range(-r - 1, r + 2):
            for c in range(-r - 1, r + 2):
                d = math.hypot(a, c)
                if d <= r + 0.5:
                    cv.box(cx + a, y - 3, cz + c, cx + a, y, cz + c, M(wall))
                    if d > r - 0.5:
                        for k in range(1, hgt + 1): cv.put(cx + a, y + k, cz + c, M(wall if rng.random() > 0.2 else wall2))
                    else:
                        cv.box(cx + a, y + 1, cz + c, cx + a, y + hgt, cz + c, 'minecraft:air')
        # 床（はしごの穴を残す）。はしごは扉の反対側の壁ぞい
        ddx, ddz = DIRS[door]
        lx, lz = cx - ddx * (r - 1), cz - ddz * (r - 1)
        lface = FACE[door]
        floors = list(range(floors_every, hgt - 2, floors_every))
        for k in floors:
            for a in range(-r, r + 1):
                for c in range(-r, r + 1):
                    if math.hypot(a, c) <= r - 0.5 and (cx + a, cz + c) != (lx, lz): cv.put(cx + a, y + k, cz + c, floor)
            cv.put(cx + ddx * (r - 2) if r >= 3 else cx, y + k - 1, cz + ddz * (r - 2) if r >= 3 else cz, 'minecraft:lantern[hanging=true]') if r >= 3 else None
        last_floor = floors[-1] if floors else 0
        cv.box(lx, y + 1, lz, lx, y + (hgt if top == 'crenel' else max(1, last_floor)), lz, f'minecraft:ladder[facing={lface}]')
        # 窓（細い）
        for k in range(3, hgt - 1, floors_every):
            for (a, c) in ((r, 0), (-r, 0), (0, r)):
                cv.put(cx + a, y + k, cz + c, 'minecraft:air'); cv.put(cx + a, y + k + 1, cz + c, 'minecraft:air') if r > 2 else None
        # 扉
        dx, dz = DIRS[door]
        for k in range(0, 3):
            for s in (-1, 0, 1) if r >= 4 else (0,):
                px, pz = cx + dx * (r - k + 1) + (s if dz else 0), cz + dz * (r - k + 1) + (s if dx else 0)
                if math.hypot(px - cx, pz - cz) > r - 1.6:
                    cv.box(px, y + 1, pz, px, y + 2, pz, 'minecraft:air')
        # 上
        if top == 'crenel':
            for a in range(-r, r + 1):
                for c in range(-r, r + 1):
                    if math.hypot(a, c) <= r + 0.5: cv.put(cx + a, y + hgt, cz + c, M(wall) if math.hypot(a, c) > r - 0.5 else floor)
            cv.put(lx, y + hgt, lz, f'minecraft:ladder[facing={lface}]')
            for a in range(-r - 1, r + 2):
                for c in range(-r - 1, r + 2):
                    d = math.hypot(a, c)
                    if r - 0.5 < d <= r + 0.5:
                        cv.put(cx + a, y + hgt + 1, cz + c, M(wall))
                        if (a + c) % 2 == 0: cv.put(cx + a, y + hgt + 2, cz + c, M(wall))
            if chest_top: cv.chest(cx + ddx * (r - 1) + (1 if ddz and r > 1 else 0), y + hgt + 1, cz + ddz * (r - 1) + (1 if ddx and r > 1 else 0), 'north', rich=rich)
        else:
            self.cone(cx, cz, r + 1, y + hgt, roof)
            if chest_top:
                cv.chest(cx + ddx * (r - 1) + (1 if ddz else 0), y + last_floor + 1, cz + ddz * (r - 1) + (1 if ddx else 0), 'north', rich=rich)
        cv.claim(cx - r - 1, cz - r - 1, cx + r + 1, cz + r + 1, 'tower')
        return y

    def cone(self, cx, cz, r, y, mat='deepslate_tile'):
        cv = self.cv
        blk = f"minecraft:{mat}s" if mat in ('deepslate_tile', 'nether_brick', 'polished_blackstone_brick') else f"minecraft:{mat}"
        k = 0
        rr = r + 0.5
        while rr > 0.4:
            for a in range(-r - 1, r + 2):
                for c in range(-r - 1, r + 2):
                    if math.hypot(a, c) <= rr: cv.put(cx + a, y + 1 + k, cz + c, blk)
            rr -= 0.7; k += 1
        cv.put(cx, y + 2 + k, cz, 'minecraft:lightning_rod')

    # ---------------------------------------------------------------- 見張り台（誰でもはしごで上がれる）
    def watchtower(self, x, z, hgt=8, rich=False):
        cv = self.cv; y = self.h(x, z)
        self.level(x - 3, z - 3, x + 3, z + 3, y, margin=2)
        for (a, c) in ((-2, -2), (2, -2), (-2, 2), (2, 2)): cv.box(x + a, y + 1, z + c, x + a, y + hgt + 3, z + c, 'minecraft:spruce_log')
        cv.box(x - 2, y + hgt, z - 2, x + 2, y + hgt, z + 2, 'minecraft:spruce_planks')
        for a in range(-2, 3):
            for c in range(-2, 3):
                if max(abs(a), abs(c)) == 2 and min(abs(a), abs(c)) < 2: cv.put(x + a, y + hgt + 1, z + c, 'minecraft:spruce_fence')
        cv.box(x - 3, y + hgt + 4, z - 3, x + 3, y + hgt + 4, z + 3, 'minecraft:spruce_slab[type=bottom]')
        cv.box(x - 2, y + hgt + 4, z - 2, x + 2, y + hgt + 4, z + 2, 'minecraft:spruce_planks')
        cv.box(x, y + 1, z + 1, x, y + hgt + 1, z + 1, 'minecraft:ladder[facing=north]')
        cv.box(x, y + 1, z + 2, x, y + hgt - 1, z + 2, 'minecraft:spruce_planks')
        cv.put(x, y + hgt + 1, z + 2, 'minecraft:air'); cv.put(x, y + hgt, z + 1, 'minecraft:ladder[facing=north]')
        cv.chest(x - 1, y + hgt + 1, z - 1, 'south', rich=rich)
        cv.put(x + 1, y + hgt + 3, z - 1, 'minecraft:lantern[hanging=true]')
        cv.claim(x - 3, z - 3, x + 3, z + 3, 'watchtower')

    # ---------------------------------------------------------------- 風車
    def windmill(self, x, z, face='s'):
        cv = self.cv; y = self.h(x, z)
        self.round_tower(x, z, 4, 13, y=y, wall='cobblestone', wall2='stone', top='cone', roof='spruce_planks', door=face, chest_top=True, floors_every=6)
        # 上半分を板に
        for a in range(-4, 5):
            for c in range(-4, 5):
                if 3.5 < math.hypot(a, c) <= 4.5:
                    for k in range(7, 14):
                        if cv.get(x + a, y + k, z + c) not in ('minecraft:air',): cv.put(x + a, y + k, z + c, 'minecraft:spruce_planks' if k % 3 else 'minecraft:stripped_spruce_log[axis=y]')
        dx, dz = DIRS[face]
        hx, hz, hy = x + dx * 5, z + dz * 5, y + 11
        cv.put(hx, hy, hz, 'minecraft:spruce_log[axis=' + ('x' if dx else 'z') + ']')
        sx, sz = hx + dx, hz + dz
        for k in range(1, 9):
            for (u, v) in ((k, 0), (-k, 0), (0, k), (0, -k)):
                px, pz = (sx + u, sz) if dz else (sx, sz + u)
                py = hy + v
                if py - y < 2: continue
                cv.put(px, py, pz, 'minecraft:spruce_fence')
                if k >= 3:
                    if u == 0: qx, qz, qy = ((px + 1, pz, py) if dz else (px, pz + 1, py))
                    else: qx, qz, qy = px, pz, py + (1 if u > 0 else -1)
                    if qy - y >= 2: cv.put(qx, qy, qz, 'minecraft:white_wool')

    # ---------------------------------------------------------------- 屋台・井戸
    def stall(self, x, z, color='red'):
        cv = self.cv; y = self.h(x, z)
        self.level(x - 2, z - 1, x + 2, z + 1, y, margin=1)
        for (a, c) in ((-2, -1), (2, -1), (-2, 1), (2, 1)): cv.box(x + a, y + 1, z + c, x + a, y + 3, z + c, 'minecraft:spruce_fence')
        for a in range(-2, 3):
            for c in range(-1, 2): cv.put(x + a, y + 4, z + c, f"minecraft:{color if (a + 2) % 2 == 0 else 'white'}_wool")
        cv.box(x - 1, y + 1, z - 1, x + 1, y + 1, z - 1, 'minecraft:spruce_slab[type=top]')
        cv.put(x - 1, y + 2, z - 1, 'minecraft:melon'); cv.put(x + 1, y + 2, z - 1, 'minecraft:pumpkin')
        cv.claim(x - 2, z - 1, x + 2, z + 1, 'stall')

    def well(self, x, z, ruined=False):
        cv = self.cv; y = self.h(x, z)
        self.level(x - 2, z - 2, x + 2, z + 2, y, margin=2)
        cv.box(x - 1, y - 4, z - 1, x + 1, y, z + 1, 'minecraft:cobblestone'); cv.box(x, y - 3, z, x, y, z, 'minecraft:water')
        for (a, c) in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            if not ruined: cv.box(x + a, y + 1, z + c, x + a, y + 3, z + c, 'minecraft:oak_fence')
        for (a, c) in ((-1, 0), (1, 0), (0, -1), (0, 1)): cv.put(x + a, y + 1, z + c, 'minecraft:cobblestone_wall')
        if not ruined:
            cv.box(x - 1, y + 4, z - 1, x + 1, y + 4, z + 1, 'minecraft:spruce_slab[type=bottom]'); cv.put(x, y + 3, z, 'minecraft:iron_chain[axis=y]')
        cv.claim(x - 2, z - 2, x + 2, z + 2, 'well')
