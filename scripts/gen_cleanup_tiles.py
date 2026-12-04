#!/usr/bin/env python3
"""1.9.305: 試合後の落とし物の清掃（br/cleanup）の区画を、会場の大きさ（scripts/map_size.json）から作る。
会場（中心±half）を 3×3 の区画（各 9×9 チャンク＝144 ブロック）で覆い、区画ごとにチャンクを読み込んで落とし物を消す。
使い方: py -3 scripts/gen_cleanup_tiles.py <repo root>"""
import sys, json, math, os
ROOT = sys.argv[1]
_cfg = json.load(open(os.path.join(ROOT, 'scripts', 'map_size.json'), encoding='utf-8')); half = _cfg.get('gen_half', _cfg['half'])
D = f"{ROOT}/data/oa/function/br/cleanup"
SPAN = 9   # チャンク
Q = math.ceil((2 * half + 1 + 16) / (SPAN * 16))   # 区画の数（1辺）
HEAD = '# 生成: scripts/gen_cleanup_tiles.py（直接編集しない）'
def pairs(fn):
    L = [HEAD]
    for i in range(SPAN):
        for j in range(SPAN):
            L += ["scoreboard players operation #pair_x br.clean = #tile_x br.clean", "scoreboard players operation #pair_z br.clean = #tile_z br.clean",
                  f"scoreboard players add #pair_x br.clean {i * 16}", f"scoreboard players add #pair_z br.clean {j * 16}",
                  "execute store result storage oa:cleanup pair.x int 1 run scoreboard players get #pair_x br.clean",
                  "execute store result storage oa:cleanup pair.z int 1 run scoreboard players get #pair_z br.clean",
                  f"function oa:br/cleanup/{fn} with storage oa:cleanup pair"]
    return '\n'.join(L) + '\n'
open(f"{D}/acquire_tile.mcfunction", 'w', encoding='utf-8', newline='\n').write(pairs('acquire_pair'))
open(f"{D}/check_tile.mcfunction", 'w', encoding='utf-8', newline='\n').write(pairs('check_pair'))
T = [HEAD, "scoreboard players operation #tile_x br.clean = #base_x br.clean", "scoreboard players operation #tile_z br.clean = #base_z br.clean"]
for q in range(Q * Q):
    xi, zi = q % Q, q // Q
    if xi: T.append(f"execute if score #quad br.clean matches {q} run scoreboard players add #tile_x br.clean {xi * SPAN * 16}")
    if zi: T.append(f"execute if score #quad br.clean matches {q} run scoreboard players add #tile_z br.clean {zi * SPAN * 16}")
T += ["data modify storage oa:cleanup forced set value []", "scoreboard players set #wait br.clean 0", "scoreboard players set #settle br.clean 0",
      "scoreboard players set #abort br.clean 0", "function oa:br/cleanup/acquire_tile",
      "execute if score #abort br.clean matches 1 run return run function oa:br/cleanup/abort", "schedule function oa:br/cleanup/wait 1t replace"]
open(f"{D}/tile.mcfunction", 'w', encoding='utf-8', newline='\n').write('\n'.join(T) + '\n')
R = [HEAD, "execute store result score #base_x br.clean run data get storage oa:br center.x", "execute store result score #base_z br.clean run data get storage oa:br center.z",
     f"scoreboard players remove #base_x br.clean {half + 8}", f"scoreboard players remove #base_z br.clean {half + 8}", "function oa:br/cleanup/origin"]
open(f"{D}/read_origin.mcfunction", 'w', encoding='utf-8', newline='\n').write('\n'.join(R) + '\n')
W = open(f"{D}/wait.mcfunction", encoding='utf-8').read()
import re
W2 = re.sub(r'execute if score #quad br.clean matches \.\.\d+ run return run function oa:br/cleanup/tile', f'execute if score #quad br.clean matches ..{Q * Q - 1} run return run function oa:br/cleanup/tile', W)
assert W2 != W or f'..{Q*Q-1} run' in W
open(f"{D}/wait.mcfunction", 'w', encoding='utf-8', newline='\n').write(W2)
print('quads', Q * Q, 'chunks/quad', SPAN * SPAN)
