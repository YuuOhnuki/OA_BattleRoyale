#!/usr/bin/env python3
"""1.9.306: 5つのBR会場（全マップ完全リニューアル。検査に失敗したマップがあれば止まる）の生成スクリプトを順に実行する（会場の大きさは scripts/map_size.json）。
使い方: py -3 scripts/build_all_maps.py <repo root>
地上（build_map_br.py）が区画の枠（map/internal/tiles の preload/wait/release と delete）を書くので、最初に実行する。"""
import subprocess, sys, os
ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
S = os.path.dirname(os.path.abspath(__file__))
env = dict(os.environ, PYTHONIOENCODING='utf-8')
for args in (['build_map_br.py'], ['build_map_nether.py'], ['build_map_cave.py'], ['build_map_sky.py'], ['build_map_end.py'], ['gen_cleanup_tiles.py']):
    print('==', ' '.join(args), flush=True)
    a = [sys.executable, os.path.join(S, args[0]), ROOT] + args[1:]
    r = subprocess.run(a, env=env)
    if r.returncode: sys.exit(f'失敗: {args[0]}')
print('全マップを作り直しました')
