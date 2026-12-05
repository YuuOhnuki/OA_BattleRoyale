#!/usr/bin/env python3
"""OA Battle Royale 1.9.305: BR会場の共通部品（大きさ・区画・関数の書き出し・生成後の検証）。

- 会場の大きさの正本は scripts/map_size.json（1.9.306：生成 gen_half=202 → 405×405、ボーダー 400、中心 0,0）。
  このファイルの HALF は生成範囲の半分（202）、PLAY_HALF は遊べる範囲の半分（200）。
- 区画は 10×10＝100（1区画 40×40、端の列だけ 45）。区画の番号は x が先に増える（0 が北西の角）。
- fill は1回 32768 ブロック以下に分ける。
- 検証（validate）：チェスト・開始地点の足場と頭上、会場の外へのはみ出し、中央から歩いて届くか（簡易）。
"""
import json, math, os, re
from collections import deque
from pathlib import Path
import numpy as np

CFG = json.loads(Path(__file__).with_name('map_size.json').read_text(encoding='utf-8'))
PLAY_HALF = int(CFG['half']); BORDER = int(CFG.get('border', 2 * PLAY_HALF))
HALF = int(CFG.get('gen_half', PLAY_HALF)); N = 2 * HALF + 1; OFF = HALF; TPS = int(CFG['tiles_per_side']); ORIGIN_Y = int(CFG['origin_y'])
MAXVOL = 32768


def edges():
    step = (2 * PLAY_HALF) // TPS
    return [-HALF + step * i for i in range(TPS)] + [HALF + 1]


def tile_rects():
    e = edges(); out = []
    for zi in range(TPS):
        for xi in range(TPS):
            out.append((e[xi], e[zi], e[xi + 1] - 1, e[zi + 1] - 1))
    return out


RECTS = tile_rects()


def inrect(r, x, z): return r[0] <= x <= r[2] and r[1] <= z <= r[3]


# ------------------------------------------------------------------ 格子
PASSABLE_PARTS = ('short_grass', 'tall_grass', 'fern', 'flower', 'dandelion', 'poppy', 'orchid', 'allium', 'bluet', 'tulip',
                  'daisy', 'cornflower', 'lily_of', 'rose_bush', 'peony', 'lilac', 'sunflower', 'carpet', 'torch', 'rail', 'snow[',
                  'button', 'pressure_plate', 'sapling', 'mushroom[', 'brown_mushroom', 'red_mushroom', 'roots', 'sprouts', 'vine',
                  'wheat', 'carrots', 'potatoes', 'beetroots', 'sweet_berry', 'dead_bush', 'water', 'ladder', 'sign', 'banner',
                  'lantern', 'candle', 'cobweb', 'pink_petals', 'leaf_litter', 'bush', 'firefly', 'glow_lichen', 'moss_carpet', 'lily_pad')


def passable(b):
    # 1.9.306: 以前は 'air' を部分一致で調べていて、st「air」s（階段）がすべて通れる扱いになっていた（検証の抜け）
    n = b.split('[')[0]
    if n in ('minecraft:snow', 'minecraft:air', 'minecraft:cave_air', 'minecraft:void_air'):
        return True
    if n.endswith('_stairs'):
        return False
    return any(p in b for p in PASSABLE_PARTS) and 'leaves' not in b and 'wool' not in b


class Canvas:
    """x,z ∈ [-HALF,HALF]、y ∈ [y0,top]（会場の原点 y=ORIGIN_Y からの相対）。"""

    def __init__(self, y0, top):
        self.y0, self.top = y0, top; self.ny = top - y0 + 1
        self.g = np.zeros((N, N, self.ny), np.uint16)
        self.pal = ['minecraft:air']; self.pid = {'minecraft:air': 0}
        self.chests = []; self.riches = []; self.ores = []; self.spawns = []; self.places = []; self.foot = []
        self.protect = np.zeros((N, N), bool)

    def P(self, b):
        if b not in self.pid:
            self.pid[b] = len(self.pal); self.pal.append(b)
        return self.pid[b]

    def inb(self, x, z): return -HALF <= x <= HALF and -HALF <= z <= HALF

    def put(self, x, y, z, b):
        x, y, z = int(x), int(y), int(z)
        if self.inb(x, z) and self.y0 <= y <= self.top:
            self.g[x + OFF, z + OFF, y - self.y0] = self.P(b)

    def get(self, x, y, z):
        x, y, z = int(x), int(y), int(z)
        if self.inb(x, z) and self.y0 <= y <= self.top:
            return self.pal[self.g[x + OFF, z + OFF, y - self.y0]]
        return 'minecraft:air'

    def box(self, x1, y1, z1, x2, y2, z2, b):
        x1, x2 = sorted((int(x1), int(x2))); y1, y2 = sorted((int(y1), int(y2))); z1, z2 = sorted((int(z1), int(z2)))
        x1, z1 = max(x1, -HALF), max(z1, -HALF); x2, z2 = min(x2, HALF), min(z2, HALF)
        y1, y2 = max(y1, self.y0), min(y2, self.top)
        if x1 > x2 or z1 > z2 or y1 > y2: return
        self.g[x1 + OFF:x2 + OFF + 1, z1 + OFF:z2 + OFF + 1, y1 - self.y0:y2 - self.y0 + 1] = self.P(b)

    def hollow(self, x1, y1, z1, x2, y2, z2, b):
        self.box(x1, y1, z1, x2, y2, z2, b); self.box(x1 + 1, y1, z1 + 1, x2 - 1, y2, z2 - 1, 'minecraft:air')

    def solid(self, x, y, z):
        return not passable(self.get(x, y, z))

    def top_y(self, x, z, ymax=None):
        """いちばん上の通れないブロックの y（なければ None）。"""
        if not self.inb(x, z): return None
        col = self.g[x + OFF, z + OFF, :]
        hi = self.ny - 1 if ymax is None else min(self.ny - 1, ymax - self.y0)
        for i in range(hi, -1, -1):
            if col[i] and not passable(self.pal[col[i]]):
                return i + self.y0
        return None

    def chest(self, x, y, z, face='north', rich=False):
        self.put(x, y, z, f'minecraft:chest[facing={face},type=single,waterlogged=false]')
        (self.riches if rich else self.chests).append((int(x), int(y), int(z)))

    def ore(self, x, y, z, kind):
        blk = {1: 'coal_ore', 2: 'deepslate_coal_ore', 3: 'redstone_ore', 4: 'deepslate_redstone_ore', 5: 'nether_quartz_ore', 6: 'nether_gold_ore'}[kind]
        self.put(x, y, z, 'minecraft:' + blk); self.ores.append((int(x), int(y), int(z), kind))

    def claim(self, x1, z1, x2, z2, name=''):
        """建物の敷地（重なり検査用）。"""
        self.foot.append((min(x1, x2), min(z1, z2), max(x1, x2), max(z1, z2), name))

    def free(self, x1, z1, x2, z2, margin=0):
        a1, b1, a2, b2 = min(x1, x2) - margin, min(z1, z2) - margin, max(x1, x2) + margin, max(z1, z2) + margin
        if a1 < -HALF + 2 or b1 < -HALF + 2 or a2 > HALF - 2 or b2 > HALF - 2: return False
        for (c1, d1, c2, d2, _) in self.foot:
            if a1 <= c2 and c1 <= a2 and b1 <= d2 and d1 <= b2: return False
        return True


# ------------------------------------------------------------------ fill の書き出し
def _rects2d(layer):
    """layer[x,z] → [(xa,xb,za,zb,id)]（x の連続を z 方向へまとめる）"""
    nx, nz = layer.shape; out = []; cur = {}
    for z in range(nz + 1):
        now = set()
        if z < nz:
            row = layer[:, z]
            if row.any():
                ch = np.flatnonzero(np.diff(row.astype(np.int64)) != 0) + 1
                st = np.concatenate(([0], ch)); en = np.concatenate((ch, [nx]))
                for a, b in zip(st, en):
                    v = int(row[a])
                    if v: now.add((int(a), int(b) - 1, v))
        for key in list(cur):
            if key not in now:
                out.append((key[0], key[1], cur[key], z - 1, key[2])); del cur[key]
        for key in now:
            if key not in cur: cur[key] = z
    return out


NO_STRICT = ('minecraft:water', 'minecraft:lava')
def fill_lines(sub, x1, z1, y0, pal, keep=None, strict=False):
    """1.9.308：strict=True なら fill/setblock に strict を付ける（隣のブロックの更新・形の更新をしない。速い）。
    状態は生成スクリプトが決めている（葉は persistent、柵・板ガラスはつながりを計算済み）。水・溶岩は流れるよう strict にしない。"""
    """sub[x,z,y]（id）→ fill/setblock の行（原点からの相対 ~）。keep(name)→False のブロックは書かない。"""
    if keep is not None:
        sub = sub.copy()
        for i, b in enumerate(pal):
            if i and not keep(b): sub[sub == i] = 0
    by = {}
    for y in range(sub.shape[2]):
        lay = sub[:, :, y]
        if not lay.any(): continue
        for r in _rects2d(lay): by.setdefault(r, []).append(y)
    lines = []
    for (xa, xb, za, zb, v), ys in by.items():
        area = (xb - xa + 1) * (zb - za + 1); maxh = max(1, MAXVOL // area)
        runs = []; s = p = ys[0]
        for y in ys[1:]:
            if y == p + 1 and y - s + 1 <= maxh: p = y; continue
            runs.append((s, p)); s = p = y
        runs.append((s, p))
        for s, p in runs:
            X1, X2, Z1, Z2, Y1, Y2 = x1 + xa, x1 + xb, z1 + za, z1 + zb, y0 + s, y0 + p
            st = ' strict' if strict and pal[v].split('[')[0] not in NO_STRICT else ''
            if X1 == X2 and Z1 == Z2 and Y1 == Y2: lines.append(f"setblock ~{X1} ~{Y1} ~{Z1} {pal[v]}{st}")
            else: lines.append(f"fill ~{X1} ~{Y1} ~{Z1} ~{X2} ~{Y2} ~{Z2} {pal[v]}{st}")
    return lines


def clear_lines(x1, z1, x2, z2, y0, y1, strict=False):
    area = (x2 - x1 + 1) * (z2 - z1 + 1); h = max(1, MAXVOL // area); out = []
    y = y0
    while y <= y1:
        out.append(f"fill ~{x1} ~{y} ~{z1} ~{x2} ~{min(y1, y + h - 1)} ~{z2} minecraft:air" + (' strict' if strict else '')); y += h
    return out


# ------------------------------------------------------------------ 区画の枠（読み込み・待ち・解放・削除）
def chunk_points(r):
    x1, z1, x2, z2 = r
    xs = sorted({max(x1, (c << 4)) for c in range(x1 >> 4, (x2 >> 4) + 1)})
    zs = sorted({max(z1, (c << 4)) for c in range(z1 >> 4, (z2 >> 4) + 1)})
    return [(x, z) for x in xs for z in zs]


def write_framework(root):
    """地上の区画（map/internal/tiles の preload/wait/release）と削除（map/internal/delete）を今の大きさで書く。
    ほかのマップの生成スクリプトは地上の preload/wait/release を写して使う。"""
    T = f"{root}/data/oa/function/map/internal/tiles"; D = f"{root}/data/oa/function/map/internal/delete"
    for d in ('preload', 'wait', 'release'): os.makedirs(f"{T}/{d}", exist_ok=True)
    for d in ('preload', 'wait', 'apply', 'clear_arena'): os.makedirs(f"{D}/{d}", exist_ok=True)
    PTS = [chunk_points(r) for r in RECTS]
    for n, r in enumerate(RECTS):
        x1, z1, x2, z2 = r; pts = PTS[n]
        # 1.9.308：次の区画のチャンクを先に読み込む（今の区画を置いている間に読み込みが進む）。
        # 元から forceload されていたか（#h<区画>_<番号>）は、前の区画と共有するチャンクは前の区画の値を引き継ぎ、新しいチャンクだけ調べる。
        # 解放は「次の区画で使わない、かつ元から forceload されていなかった」チャンクだけ（#rel_all=1 のときは次の区画の分も含めて全部）。
        pre = ['execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water']
        if n == 0:
            pre += [f"execute store success score #h0_{i} oa.map2 run forceload query ~{x} ~{z}" for i, (x, z) in enumerate(pts)]
            pre += [f"forceload add ~{x1} ~{z1} ~{x2} ~{z2}"]
        if n + 1 < len(RECTS):
            nx1, nz1, nx2, nz2 = RECTS[n + 1]
            for k, c in enumerate(PTS[n + 1]):
                if c in pts: pre.append(f"scoreboard players operation #h{n + 1}_{k} oa.map2 = #h{n}_{pts.index(c)} oa.map2")
                else: pre.append(f"execute store success score #h{n + 1}_{k} oa.map2 run forceload query ~{c[0]} ~{c[1]}")
            pre.append(f"forceload add ~{nx1} ~{nz1} ~{nx2} ~{nz2}")
        # 1区画目以外は前の区画の preload が先に読み込みを始めている。念のため今の区画も加える（すでに forceload なら何もしない）
        if n > 0: pre.append(f"forceload add ~{x1} ~{z1} ~{x2} ~{z2}")
        pre += ['data modify storage oa_map2:job holding set value 1b', 'function oa:map/internal/job/wait']
        wait = ['scoreboard players set #ready oa.map2 1'] + [f"execute unless loaded ~{x} ~0 ~{z} run scoreboard players set #ready oa.map2 0" for (x, z) in pts]
        wait += ['execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 1t replace',
                 f"function oa:map/internal/tiles/apply/{n}"]
        nxt = PTS[n + 1] if n + 1 < len(RECTS) else []
        rel = []
        for i_, c in enumerate(pts):
            if c in nxt: rel.append(f"execute if score #rel_all oa.map2 matches 1 if score #h{n}_{i_} oa.map2 matches 0 run forceload remove ~{c[0]} ~{c[1]}")
            else: rel.append(f"execute if score #h{n}_{i_} oa.map2 matches 0 run forceload remove ~{c[0]} ~{c[1]}")
        for k, c in enumerate(nxt):
            if c not in pts: rel.append(f"execute if score #rel_all oa.map2 matches 1 if score #h{n + 1}_{k} oa.map2 matches 0 run forceload remove ~{c[0]} ~{c[1]}")
        rel += ['data modify storage oa_map2:job holding set value 0b']
        Path(f"{T}/preload/{n}.mcfunction").write_text('\n'.join(pre) + '\n', encoding='utf-8')
        Path(f"{T}/wait/{n}.mcfunction").write_text('\n'.join(wait) + '\n', encoding='utf-8')
        Path(f"{T}/release/{n}.mcfunction").write_text('\n'.join(rel) + '\n', encoding='utf-8')
        # 削除は従来どおり1区画ずつ（独自の印 #had<番号> と delete/release）
        opre = [f"execute store success score #had{i} oa.map2 run forceload query ~{x} ~{z}" for i, (x, z) in enumerate(pts)] + [f"forceload add ~{x1} ~{z1} ~{x2} ~{z2}", 'data modify storage oa_map2:job holding set value 1b']
        orel = [f"execute if score #had{i} oa.map2 matches 0 run forceload remove ~{x} ~{z}" for i, (x, z) in enumerate(pts)] + ['data modify storage oa_map2:job holding set value 0b']
        os.makedirs(f"{D}/release", exist_ok=True)
        Path(f"{D}/release/{n}.mcfunction").write_text('\n'.join(orel) + '\n', encoding='utf-8')
        # 削除
        dpre = ['scoreboard players set #delete_wait oa.map2 0'] + opre + ['schedule function oa:map/internal/delete/wait 1t replace']
        dwait = ['scoreboard players add #delete_wait oa.map2 1'] + wait[:-2] + [
            'execute if score #ready oa.map2 matches 0 if score #delete_wait oa.map2 matches 300.. run return run function oa:map/internal/delete/failed',
            'execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/delete/wait 2t replace',
            f"function oa:map/internal/delete/apply/{n}"]
        area = (x2 - x1 + 1) * (z2 - z1 + 1); h = MAXVOL // area
        clr = ['# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。']
        y = 0
        while y <= 160:
            clr.append(f"fill ~{x1} {y} ~{z1} ~{x2} {min(160, y + h - 1)} ~{z2} minecraft:air"); y += h
        for tag in ('br.chest', 'br.ore', 'br.matchloot', 'br.supply_wait', 'br.supply_crate', 'oa.gim', 'oa.mdeco', 'oa.isle'):
            clr.append(f"execute positioned ~{x1} 0 ~{z1} run kill @e[tag={tag},dx={x2 - x1},dy=160,dz={z2 - z1}]")
        app = ['# 生成: scripts/mapkit.py（直接編集しない）', 'scoreboard players set #stage oa.map2 3',
               f"function oa:map/internal/delete/clear_arena/{n}", f"function oa:map/internal/delete/release/{n}", 'function oa:map/internal/delete/advance']
        Path(f"{D}/preload/{n}.mcfunction").write_text('\n'.join(dpre) + '\n', encoding='utf-8')
        Path(f"{D}/wait/{n}.mcfunction").write_text('\n'.join(dwait) + '\n', encoding='utf-8')
        Path(f"{D}/clear_arena/{n}.mcfunction").write_text('\n'.join(clr) + '\n', encoding='utf-8')
        Path(f"{D}/apply/{n}.mcfunction").write_text('\n'.join(app) + '\n', encoding='utf-8')


def copy_framework(root, out, ns):
    """地上の preload/wait/release を、名前空間を変えてほかのマップへ写す。"""
    src = f"{root}/data/oa/function/map/internal/tiles"
    for d in ('preload', 'wait', 'release'):
        os.makedirs(f"{out}/{d}", exist_ok=True)
        for n in range(TPS * TPS):
            t = Path(f"{src}/{d}/{n}.mcfunction").read_text(encoding='utf-8').replace('oa:map/internal/tiles/', ns + '/')
            Path(f"{out}/{d}/{n}.mcfunction").write_text(t, encoding='utf-8')


# ------------------------------------------------------------------ 区画の中身（配置・登録）
def write_tiles(root, out, ns, cv, chest_table='oa:br/chest_basic', rich_table='oa:br/chest_site', extra=None, head='# 生成: scripts/mapkit.py（直接編集しない）'):
    """cv（Canvas）を 100 区画の place/apply に書く。extra(n, rect)→ 追加の行（gim の召喚など）。"""
    os.makedirs(f"{out}/place", exist_ok=True); os.makedirs(f"{out}/apply", exist_ok=True)
    copy_framework(root, out, ns)
    total = 0; dy = cv.top - cv.y0
    for n, r in enumerate(RECTS):
        x1, z1, x2, z2 = r
        sub = cv.g[x1 + OFF:x2 + OFF + 1, z1 + OFF:z2 + OFF + 1, :]
        # 1.9.308：消去と地形・建物は strict（更新なし）。水は最後に、流れるよう strict なしで置く
        lines = [head, 'scoreboard players set #stage oa.map2 1'] + clear_lines(x1, z1, x2, z2, cv.y0, cv.top, strict=True)
        lines += fill_lines(sub, x1, z1, cv.y0, cv.pal, keep=lambda b: 'water' not in b.split('[')[0] or 'waterlogged' in b, strict=True)
        lines += fill_lines(sub, x1, z1, cv.y0, cv.pal, keep=lambda b: b.split('[')[0] == 'minecraft:water')
        total += len(lines)
        Path(f"{out}/place/{n}.mcfunction").write_text('\n'.join(lines) + '\n', encoding='utf-8')
        cs = [c for c in cv.chests if inrect(r, c[0], c[2])]; rs = [c for c in cv.riches if inrect(r, c[0], c[2])]
        os_ = [o for o in cv.ores if inrect(r, o[0], o[2])]
        A = [head, f"execute if score #mode oa.map2 matches 0 run function {ns}/place/{n}", "execute if score #state oa.map2 matches 2 run return 0"]
        for tag in ('br.chest', 'br.ore'):
            A.append(f"execute positioned ~{x1} ~{cv.y0} ~{z1} run kill @e[type=minecraft:marker,tag={tag},dx={x2 - x1},dy={dy},dz={z2 - z1}]")
        A += ["scoreboard players set #stage oa.map2 2", f"scoreboard players set #expectedc oa.map2 {len(cs) + len(rs)}",
              f"scoreboard players set #expectedo oa.map2 {len(os_)}", "scoreboard players set #localc oa.map2 0", "scoreboard players set #localo oa.map2 0"]
        ORE = {1: 'coal_ore', 2: 'deepslate_coal_ore', 3: 'redstone_ore', 4: 'deepslate_redstone_ore', 5: 'nether_quartz_ore', 6: 'nether_gold_ore'}
        for (x, y, z, k) in os_:
            A.append(f"execute positioned ~{x} ~{y} ~{z} if block ~ ~ ~ minecraft:{ORE[k]} align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_{k}")
        for (x, y, z) in rs:
            A.append(f"execute positioned ~{x} ~{y} ~{z} if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest_rich")
        for (x, y, z) in cs:
            A.append(f"execute positioned ~{x} ~{y} ~{z} if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest")
        for (x, y, z) in rs:
            A.append(f"execute if score #mode oa.map2 matches 0 positioned ~{x} ~{y} ~{z} if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot {rich_table}")
        for (x, y, z) in cs:
            A.append(f"execute if score #mode oa.map2 matches 0 positioned ~{x} ~{y} ~{z} if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot {chest_table}")
        if extra: A += extra(n, r)
        A += [f"execute unless score #localc oa.map2 matches {len(cs) + len(rs)} run return run function oa:map/internal/job/failed",
              f"execute unless score #localo oa.map2 matches {len(os_)} run return run function oa:map/internal/job/failed",
              "scoreboard players operation #chests oa.map2 += #localc oa.map2", "scoreboard players operation #ores oa.map2 += #localo oa.map2",
              f"function {ns}/release/{n}", "scoreboard players add #tile oa.map2 1",
              "execute store result storage oa_map2:args tile int 1 run scoreboard players get #tile oa.map2",
              f"execute if score #tile oa.map2 matches {TPS * TPS}.. run return run function oa:map/internal/job/finish",
              "schedule function oa:map/internal/job/next 1t replace"]
        Path(f"{out}/apply/{n}.mcfunction").write_text('\n'.join(A) + '\n', encoding='utf-8')
    return total


def write_post(path, dim, label, spawns, places, head):
    pts = ",".join(f"{{x:{x}.5d,y:{y + ORIGIN_Y}.0d,z:{z}.5d}}" for x, y, z in spawns)
    key = path.replace('\\', '/').split('/maps/')[1].split('/')[0]
    L = [f"{head}。生成完了後に呼ばれる（開始地点と地点名の登録）",
         f'data modify storage oa:spawn_points dim set value "{dim}"', f"data modify storage oa:spawn_points points set value [{pts}]",
         f"data modify storage oa:maps layout.{key} set value []"]
    for (x, z, name) in places:
        L.append(f'data modify storage oa:maps layout.{key} append value {{x:{int(x)},z:{int(z)},name:"{name}"}}')
    L.append(f'tellraw @a[tag=br.admin] {{text:"{label}の開始地点を{len(spawns)}か所登録しました。",color:"green"}}')
    Path(path).write_text('\n'.join(L) + '\n', encoding='utf-8')


def write_supply_region(path, places, head, near=55):
    """空中補給の場所名。1.9.307 から地図に名前が出る地点（ランドマーク）だけを使う。
    いちばん近い地点から near ブロック以内なら「<名前>のあたり」、それより遠ければ「<名前>の北東」のように方角を付ける（北＝z の負の向き）。"""
    T = 'br.tmp'
    L = [f"{head}。空中補給の場所名（中心からの相対座標 #rx,#rz は br/supply/region で計算済み）。地図に名前が出る地点のうち、いちばん近い所と方角",
         f'scoreboard players set #rbest {T} 2147483647', f'scoreboard players set #rbi {T} 0']
    for i, (x, z, name) in enumerate(places):
        L += [f'scoreboard players operation #rsx {T} = #rx {T}', f"scoreboard players remove #rsx {T} {int(x)}" if x >= 0 else f"scoreboard players add #rsx {T} {-int(x)}",
              f'scoreboard players operation #rsz {T} = #rz {T}', f"scoreboard players remove #rsz {T} {int(z)}" if z >= 0 else f"scoreboard players add #rsz {T} {-int(z)}",
              f'scoreboard players operation #rdx {T} = #rsx {T}', f'scoreboard players operation #rdx {T} *= #rsx {T}',
              f'scoreboard players operation #rdz {T} = #rsz {T}', f'scoreboard players operation #rdz {T} *= #rsz {T}',
              f'scoreboard players operation #rdx {T} += #rdz {T}',
              f'execute if score #rdx {T} < #rbest {T} run scoreboard players operation #rbx {T} = #rsx {T}',
              f'execute if score #rdx {T} < #rbest {T} run scoreboard players operation #rbz {T} = #rsz {T}',
              f'execute if score #rdx {T} < #rbest {T} run scoreboard players set #rbi {T} {i}',
              f'execute if score #rdx {T} < #rbest {T} run scoreboard players operation #rbest {T} = #rdx {T}']
    # 方角：0＝近い、1北 2北東 3東 4南東 5南 6南西 7西 8北西（22.5°の境目は 5:2 の比で近似）
    L += [f'scoreboard players set #rdir {T} 0', f'scoreboard players set #rk2 {T} 2', f'scoreboard players set #rk5 {T} 5',
          f'scoreboard players operation #rax {T} = #rbx {T}', f'execute if score #rax {T} matches ..-1 run scoreboard players operation #rax {T} *= #rk_1 {T}',
          f'scoreboard players operation #raz {T} = #rbz {T}', f'execute if score #raz {T} matches ..-1 run scoreboard players operation #raz {T} *= #rk_1 {T}',
          f'scoreboard players operation #ra2 {T} = #rax {T}', f'scoreboard players operation #ra2 {T} *= #rk2 {T}',
          f'scoreboard players operation #ra5 {T} = #rax {T}', f'scoreboard players operation #ra5 {T} *= #rk5 {T}',
          f'scoreboard players operation #rz2 {T} = #raz {T}', f'scoreboard players operation #rz2 {T} *= #rk2 {T}',
          f'scoreboard players operation #rz5 {T} = #raz {T}', f'scoreboard players operation #rz5 {T} *= #rk5 {T}',
          # 東西が主（|z|*5 < |x|*2）／南北が主（|x|*5 < |z|*2）／斜め
          f'execute if score #rz5 {T} < #ra2 {T} if score #rbx {T} matches 1.. run scoreboard players set #rdir {T} 3',
          f'execute if score #rz5 {T} < #ra2 {T} if score #rbx {T} matches ..0 run scoreboard players set #rdir {T} 7',
          f'execute if score #ra5 {T} < #rz2 {T} if score #rbz {T} matches ..0 run scoreboard players set #rdir {T} 1',
          f'execute if score #ra5 {T} < #rz2 {T} if score #rbz {T} matches 1.. run scoreboard players set #rdir {T} 5',
          f'execute if score #rdir {T} matches 0 if score #rbx {T} matches 1.. if score #rbz {T} matches ..0 run scoreboard players set #rdir {T} 2',
          f'execute if score #rdir {T} matches 0 if score #rbx {T} matches 1.. if score #rbz {T} matches 1.. run scoreboard players set #rdir {T} 4',
          f'execute if score #rdir {T} matches 0 if score #rbx {T} matches ..0 if score #rbz {T} matches 1.. run scoreboard players set #rdir {T} 6',
          f'execute if score #rdir {T} matches 0 if score #rbx {T} matches ..0 if score #rbz {T} matches ..0 run scoreboard players set #rdir {T} 8',
          f'execute if score #rbest {T} matches ..{near * near} run scoreboard players set #rdir {T} 0']
    L.insert(3, f'scoreboard players set #rk_1 {T} -1')
    DIRS = ['のあたり', 'の北', 'の北東', 'の東', 'の南東', 'の南', 'の南西', 'の西', 'の北西']
    for i, (x, z, name) in enumerate(places):
        for d, suf in enumerate(DIRS):
            L.append(f'execute if score #rbi {T} matches {i} if score #rdir {T} matches {d} run data modify storage oa:supply region set value "{name}{suf}"')
    Path(path).write_text('\n'.join(L) + '\n', encoding='utf-8')


# ------------------------------------------------------------------ 検証
def validate(cv, name, start=(0, 0), need_reach=0.9, log=print, start_y=None, strict=False):
    """生成後の検査。戻り値は dict（問題の数など）。致命的な問題は AssertionError。"""
    rep = {'map': name, 'chests': len(cv.chests), 'riches': len(cv.riches), 'ores': len(cv.ores), 'spawns': len(cv.spawns)}
    # 敷地の重なり
    ov = 0
    F = cv.foot
    for i in range(len(F)):
        for j in range(i + 1, len(F)):
            a, b = F[i], F[j]
            if a[0] <= b[2] and b[0] <= a[2] and a[1] <= b[3] and b[1] <= a[3]: ov += 1
    rep['overlaps'] = ov
    # 会場の外へのはみ出し（端から1ブロックの所に物がないか：端は外壁だけ）
    # チェスト：下が固体・上が空き・横のどこかに立てる所
    bad_chest = []
    for (x, y, z) in cv.chests + cv.riches:
        ok_side = False
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if passable(cv.get(x + dx, y, z + dz)) and passable(cv.get(x + dx, y + 1, z + dz)) and cv.solid(x + dx, y - 1, z + dz): ok_side = True
        if not passable(cv.get(x, y + 1, z)) or not ok_side or 'chest' not in cv.get(x, y, z): bad_chest.append((x, y, z))
    rep['bad_chests'] = len(bad_chest)
    bad_sp = [(x, y, z) for (x, y, z) in cv.spawns if not (cv.solid(x, y - 1, z) and passable(cv.get(x, y, z)) and passable(cv.get(x, y + 1, z)) and 'water' not in cv.get(x, y, z) and 'lava' not in cv.get(x, y - 1, z))]
    rep['bad_spawns'] = len(bad_sp)
    # 歩いて届くか（立てるセル：足もとが固体、足と頭が通れる。段差 ±1、落下は4まで、水は泳げる）
    stand = {}
    S = np.zeros(cv.g.shape, bool)
    # 1.9.306: 扉・柵のゲートは開けて通れる（以前は通れない扱いで、建物の中へは壁越しの近さで「届く」と数えていた）
    pas = np.array([passable(b) or (strict and (('_door' in b and 'trapdoor' not in b) or 'fence_gate' in b)) for b in cv.pal]); water = np.array(['water' in b.split('[')[0] and 'waterlogged' not in b for b in cv.pal])
    P = pas[cv.g]; Wt = water[cv.g]
    S[:, :, 1:-1] = (~P[:, :, :-2]) & P[:, :, 1:-1] & P[:, :, 2:]
    S[:, :, 1:-1] |= Wt[:, :, 1:-1] & P[:, :, 2:]
    sx, sz = start[0] + OFF, start[1] + OFF
    ys = np.flatnonzero(S[sx, sz]);
    if len(ys) == 0:
        # 近くで探す
        for d in range(1, 30):
            found = False
            for a in range(-d, d + 1):
                for b in (-d, d):
                    for (u, v) in ((sx + a, sz + b), (sx + b, sz + a)):
                        if 0 <= u < N and 0 <= v < N and S[u, v].any(): sx, sz = u, v; found = True; break
                    if found: break
                if found: break
            if found: break
        ys = np.flatnonzero(S[sx, sz])
    lad = np.array(['ladder' in b or 'vine' in b for b in cv.pal])
    Ld = lad[cv.g]
    S[:, :, :-1] |= Ld[:, :, :-1] & P[:, :, 1:]
    seen = np.zeros(cv.g.shape, bool)
    q = deque()
    y_start = int(ys.min()) if len(ys) else 0
    if start_y is not None: y_start = start_y - cv.y0
    q.append((sx, sz, y_start)); seen[sx, sz, y_start] = True
    ny = cv.ny
    while q:
        x, z, y = q.popleft()
        inw = Wt[x, z, y]; onl = Ld[x, z, y]
        ups = (2, 1) if inw else (1,)
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            u, v = x + dx, z + dz
            if not (0 <= u < N and 0 <= v < N): continue
            for dy in ups + (0, -1, -2, -3, -4):
                w = y + dy
                if 0 <= w < ny and S[u, v, w]:
                    if dy > 0 and not P[x, z, min(ny - 1, y + 2)]: continue
                    if not seen[u, v, w]: seen[u, v, w] = True; q.append((u, v, w))
                    break
        for dy in (1, -1):
            w = y + dy
            if 0 <= w < ny and S[x, z, w] and not seen[x, z, w] and (onl or Ld[x, z, w] or (inw and Wt[x, z, w])):
                seen[x, z, w] = True; q.append((x, z, w))
    def reached(x, y, z, r=1 if strict else 2):
        X, Z = x + OFF, z + OFF; Y = y - cv.y0
        dy = 1 if strict else 2
        return seen[max(0, X - r):X + r + 1, max(0, Z - r):Z + r + 1, max(0, Y - dy):Y + dy + 1].any()
    un_c = [c for c in cv.chests + cv.riches if not reached(*c)]
    un_s = [s for s in cv.spawns if not reached(*s)]
    rep['unreached_chests'] = len(un_c); rep['unreached_spawns'] = len(un_s)
    rep['walk_cells'] = int(seen.sum())
    log(json.dumps(rep, ensure_ascii=False))
    if bad_chest: log('bad chests (first 10): ' + str(bad_chest[:10]))
    if bad_sp: log('bad spawns: ' + str(bad_sp[:10]))
    if un_c: log('unreached chests (first 10): ' + str(un_c[:10]))
    if un_s: log('unreached spawns: ' + str(un_s[:10]))
    return rep, bad_chest, un_c, un_s


# ------------------------------------------------------------------ 画像（真上から）
COLORS = {
    'grass_block': (96, 150, 60), 'dirt': (120, 85, 55), 'coarse_dirt': (110, 80, 55), 'podzol': (100, 70, 40), 'stone': (125, 125, 125),
    'andesite': (135, 135, 135), 'cobblestone': (115, 115, 115), 'mossy': (95, 120, 80), 'gravel': (135, 128, 125), 'sand': (215, 200, 150),
    'water': (60, 100, 200), 'snow': (240, 245, 250), 'oak_leaves': (60, 115, 40), 'birch_leaves': (110, 150, 70), 'spruce_leaves': (45, 85, 55),
    'dark_oak_leaves': (40, 85, 30), 'cherry_leaves': (235, 165, 200), 'log': (100, 75, 45), 'planks': (165, 130, 85), 'stone_brick': (120, 120, 120),
    'brick': (150, 85, 70), 'terracotta': (160, 90, 65), 'deepslate': (75, 75, 80), 'path': (150, 125, 75), 'farmland': (110, 75, 45),
    'wheat': (200, 180, 80), 'hay': (210, 180, 60), 'wool': (230, 230, 230), 'calcite': (225, 225, 220), 'tuff': (110, 110, 100),
    'mud': (70, 60, 55), 'packed_ice': (150, 180, 230), 'lava': (230, 100, 20), 'blackstone': (45, 40, 45), 'netherrack': (110, 45, 45),
    'basalt': (80, 80, 85), 'soul': (85, 65, 50), 'crimson': (150, 30, 40), 'warped': (30, 120, 110), 'end_stone': (220, 220, 160),
    'purpur': (170, 125, 170), 'obsidian': (25, 20, 35), 'glass': (200, 225, 235), 'slate': (70, 70, 75),
}


def color_of(b):
    n = b.split('[')[0].replace('minecraft:', '')
    if n in COLORS: return COLORS[n]
    for k, v in COLORS.items():
        if k in n: return v
    return (150, 150, 150)


def render(cv, path, scale=1, bg=(30, 30, 40)):
    from PIL import Image
    img = Image.new('RGB', (N, N), bg); px = img.load()
    cache = {}
    for xi in range(N):
        col = cv.g[xi]
        nz = col != 0
        for zi in range(N):
            idx = np.flatnonzero(nz[zi])
            if not len(idx): continue
            i = int(idx[-1]); v = int(col[zi, i])
            c = cache.get(v)
            if c is None: c = cache[v] = color_of(cv.pal[v])
            sh = max(0.6, min(1.35, 1 + (i + cv.y0) * 0.012))
            px[xi, zi] = tuple(min(255, int(ch * sh)) for ch in c)
    if scale != 1: img = img.resize((N * scale, N * scale), Image.NEAREST)
    img.save(path)
    return img
