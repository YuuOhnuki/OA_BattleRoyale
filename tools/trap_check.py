#!/usr/bin/env python3
"""入ると出られない場所（落とし穴・水から上がれない湖・柵の囲い）を、生成済みの会場データから探す（1.9.311）。
使い方: py -3 tools/trap_check.py <repo root> <key> [--start x,z] [--min 4] [--drop 12]
  source/map_<key>_target.npz を読み、start（既定は中心の近く）から歩いて行けるマスのうち、start へ戻れないマスを塊ごとに出す。
  動きの条件は scripts/trapcheck.py。生成のとき（mapbase.export）も同じ検査で小さな窪みを埋め、残りを check_<key>.json の traps に書く。
"""
import sys, os, json
import numpy as np

ROOT = sys.argv[1]; KEY = sys.argv[2]
def arg(n, d=None): return sys.argv[sys.argv.index(n) + 1] if n in sys.argv else d
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import trapcheck as tc

d = np.load(f'{ROOT}/source/map_{KEY}_target.npz'); g = d['grid']; pal = [str(p) for p in d['palette']]; y0 = int(d['y0'])
start = tuple(map(int, arg('--start', '0,0').split(',')))
trap, groups, walk = tc.find_traps(g, pal, start, int(arg('--drop', 12)))
print(json.dumps({'map': KEY, 'walk': walk, 'trap_cells': len(trap)}, ensure_ascii=False))
for comp in groups:
    if len(comp) < int(arg('--min', 4)): break
    print(json.dumps(tc.describe(g, pal, y0, comp), ensure_ascii=False))
