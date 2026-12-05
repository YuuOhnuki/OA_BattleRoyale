"""1.9.311：入ると出られない場所（落とし穴・水から上がれない湖・柵の囲い）を探して、小さいものは埋める。
動きの条件（mapkit.validate より実際の操作に近い）：
  - 陸：段差は上り1まで（上るときは今のマスの頭上+1も空いていること。足もとが階段・下付きハーフなら跳ばずに上れる）、飛び降りは drop まで。
  - 水：泳いで上下に動ける。水から陸へは1段まで（水面と同じ高さの床、または足のマスが水の1つ上）。
  - 柵・塀・鉄格子・板ガラスの上には跳び乗れない（高さ1.5）。はしご・つるは上下に動ける。溶岩の上には立たない。
start から行けるマスのうち、start へ戻れないマスを「出られない場所」とする。
"""
from collections import deque, defaultdict
import numpy as np
from mapkit import passable, OFF, N

NB14 = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1), (1, 0, 1), (1, 0, -1), (-1, 0, 1), (-1, 0, -1), (0, 1, 1), (0, 1, -1), (0, -1, 1), (0, -1, -1))


def _masks(g, pal):
    pas = np.array([passable(b) for b in pal])
    water = np.array(['water' in b.split('[')[0] and 'waterlogged' not in b for b in pal])
    lava = np.array(['lava' in b.split('[')[0] for b in pal])
    lad = np.array(['ladder' in b or 'vine' in b for b in pal])
    tall = np.array([any(k in b.split('[')[0] for k in ('_fence', '_wall', 'iron_bars', 'glass_pane', 'chain')) and 'gate' not in b and 'sign' not in b for b in pal])
    step = np.array([b.split('[')[0].endswith('_stairs') or ('_slab' in b and 'type=bottom' in b) for b in pal])
    P = pas[g]; Wt = water[g]; Ld = lad[g]; Lv = lava[g]
    S = np.zeros(g.shape, bool)
    S[:, :, 1:-1] = (~P[:, :, :-2]) & P[:, :, 1:-1] & P[:, :, 2:] & ~Lv[:, :, :-2]
    S[:, :, 1:-1] |= Wt[:, :, 1:-1] & P[:, :, 2:]
    S[:, :, :-1] |= Ld[:, :, :-1] & P[:, :, 1:]
    TALLF = np.zeros(g.shape, bool); TALLF[:, :, 1:] = tall[g][:, :, :-1]
    STEPF = np.zeros(g.shape, bool); STEPF[:, :, 1:] = step[g][:, :, :-1]
    return P, Wt, Ld, S, TALLF, STEPF


def find_traps(g, pal, start, drop=12):
    """start=(x, z) 会場の座標。戻り値 (trap の集合〔格子の添字 (u, v, w)〕, 塊のリスト〔大きい順〕, 歩けるマスの数)。"""
    P, Wt, Ld, S, TALLF, STEPF = _masks(g, pal)
    ny = g.shape[2]
    def find_start():
        sx, sz = start[0] + OFF, start[1] + OFF
        for r in range(0, 40):
            for a in range(-r, r + 1):
                for (u, v) in ((sx + a, sz - r), (sx + a, sz + r), (sx - r, sz + a), (sx + r, sz + a)):
                    if 0 <= u < N and 0 <= v < N:
                        ys = np.flatnonzero(S[u, v] & ~Wt[u, v])
                        if len(ys): return (u, v, int(ys.min()))
        return None
    downs = tuple(range(0, -drop - 1, -1))
    def succ(x, z, y):
        out = []
        inw = Wt[x, z, y]; onl = Ld[x, z, y]
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            u, v = x + dx, z + dz
            if not (0 <= u < N and 0 <= v < N): continue
            for dy in (1,) + downs:
                w = y + dy
                if 0 <= w < ny and S[u, v, w]:
                    if dy > 0:   # 上れないとき：水中なら同じ高さへ横に泳ぐ。陸ならその向きへは進めない
                        blocked = (not P[x, z, min(ny - 1, y + 2)] and not STEPF[u, v, w]) or (TALLF[u, v, w] and not Ld[u, v, w])
                        if blocked:
                            if inw and S[u, v, y]: out.append((u, v, y))
                            break
                    if dy == 0 and TALLF[u, v, w] and not TALLF[x, z, y] and not inw: break
                    out.append((u, v, w)); break
        for dy in (1, -1):
            w = y + dy
            if 0 <= w < ny and S[x, z, w] and (onl or Ld[x, z, w] or (inw and Wt[x, z, w])):
                out.append((x, z, w))
        return out
    st = find_start()
    if st is None: return set(), [], 0
    seen = {st}; q = deque([st]); pred = defaultdict(list)
    while q:
        c = q.popleft()
        for n in succ(*c):
            pred[n].append(c)
            if n not in seen: seen.add(n); q.append(n)
    back = {st}; q = deque([st])
    while q:
        c = q.popleft()
        for p in pred.get(c, ()):
            if p not in back: back.add(p); q.append(p)
    trap = seen - back
    lab = set(); groups = []
    for c in trap:
        if c in lab: continue
        comp = [c]; lab.add(c); dq = deque([c])
        while dq:
            x, z, y = dq.popleft()
            for dx, dz, dy in NB14:
                n = (x + dx, z + dz, y + dy)
                if n in trap and n not in lab: lab.add(n); comp.append(n); dq.append(n)
        groups.append(comp)
    groups.sort(key=len, reverse=True)
    return trap, groups, len(seen)


def describe(g, pal, y0, comp):
    a = np.array(comp)
    wet = int(sum(1 for c in comp if 'water' in pal[g[c]]))
    return {'n': len(comp), 'water': wet, 'x': [int(a[:, 0].min()) - OFF, int(a[:, 0].max()) - OFF], 'z': [int(a[:, 1].min()) - OFF, int(a[:, 1].max()) - OFF],
            'y': [int(a[:, 2].min()) + y0, int(a[:, 2].max()) + y0]}


def fill_small(cv, start, max_n=40, rounds=4, keep=()):
    """小さな「出られない場所」（水なし・max_n マス以下）の床を1段ずつ上げる（足のマスを下の床と同じブロックで埋める）。
    keep：近くを埋めない座標（チェストなど）。戻り値 (埋めたマスの数, 最後に残った塊の説明)。"""
    filled = 0
    keepset = {(x + OFF, z + OFF) for (x, y, z) in keep}
    for _ in range(rounds):
        trap, groups, _w = find_traps(cv.g, cv.pal, start)
        did = 0
        for comp in groups:
            if len(comp) > max_n: continue
            if any('water' in cv.pal[cv.g[c]] for c in comp): continue
            if any((u + du, v + dv) in keepset for (u, v, w) in comp for du in (-1, 0, 1) for dv in (-1, 0, 1)): continue
            for (u, v, w) in comp:
                if cv.pal[cv.g[u, v, w]] != 'minecraft:air' or w < 1: continue
                below = cv.pal[cv.g[u, v, w - 1]]
                mat = below if not any(k in below for k in ('stairs', 'slab', 'fence', 'wall', 'chest', 'barrel', 'leaves', 'magma', 'campfire')) else 'minecraft:stone'
                cv.g[u, v, w] = cv.P(mat.split('[')[0] if '[' in mat and 'log' not in mat and 'basalt' not in mat else mat); did += 1
        filled += did
        if not did: break
    trap, groups, walk = find_traps(cv.g, cv.pal, start)
    return filled, walk, [describe(cv.g, cv.pal, cv.y0, c) for c in groups[:20]], len(trap)
