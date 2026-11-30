"""1.9.292：練習場の仕上げ（激流の水場・模擬戦の闘技場・入口の移動ボタンと案内図・外周の生垣・花・夜の明かり・道）。

使い方: py -3 scripts/gen_practice_garden.py <repo root>
出力: data/oa/function/practice/garden/{build,update,wait}.mcfunction

練習場の今の組み立て（practice/build・ext_build・catalog/build・kb/build）の fill/setblock を読み、
地面より上に物がある所を避けて置く（避けられない所は木を丸ごと消す）。座標は練習場の原点（0 64 0）からの相対。
入場時に storage oa:practice garden の版を見て、違えば作り直す（practice/tick）。練習場を作り直すと（practice/build_wait）消えて、また作る。
"""
import random
import re
import sys
from pathlib import Path

ROOT = Path(sys.argv[1])
P = ROOT / 'data/oa/function/practice'
OUT = P / 'garden'
VERSION = 292
HEAD = '# 生成: scripts/gen_practice_garden.py（直接編集しない）'

# ---------------------------------------------------------------- 今の練習場を読む
rx = re.compile(r'^(fill|setblock) ~(-?\d*) ~(-?\d*) ~(-?\d*)(?: ~(-?\d*) ~(-?\d*) ~(-?\d*))? (\S+?)(?:\[.*?\])?(?:\{.*\})?(?: (replace|keep|destroy|hollow|outline)(?: (\S+))?)?$')


def iv(v):
    return int(v) if v not in ('', None) else 0


blocks = {}
for f in [P / 'build.mcfunction', P / 'ext_build.mcfunction', P / 'catalog/build.mcfunction', P / 'kb/build.mcfunction']:
    for line in open(f, encoding='utf8'):
        line = line.strip()
        if line.startswith('execute ') and ' run ' in line and ('fill ' in line or 'setblock ' in line):
            line = line[line.rindex(' run ') + 5:]
        m = rx.match(line)
        if not m:
            continue
        x1, y1, z1 = iv(m.group(2)), iv(m.group(3)), iv(m.group(4))
        x2, y2, z2 = (iv(m.group(5)), iv(m.group(6)), iv(m.group(7))) if m.group(1) == 'fill' else (x1, y1, z1)
        b = m.group(8).replace('minecraft:', '')
        mode, filt = m.group(9), (m.group(10) or '').replace('minecraft:', '')
        for x in range(min(x1, x2), max(x1, x2) + 1):
            for z in range(min(z1, z2), max(z1, z2) + 1):
                for y in range(min(y1, y2), max(y1, y2) + 1):
                    if not (-3 <= y < 40):
                        continue
                    k = (x, y, z)
                    if mode == 'replace' and filt and blocks.get(k, 'air') != filt:
                        continue
                    if mode == 'keep' and blocks.get(k, 'air') != 'air':
                        continue
                    if mode == 'outline' and x not in (x1, x2) and y not in (y1, y2) and z not in (z1, z2):
                        continue
                    blocks[k] = 'air' if (mode == 'hollow' and x not in (x1, x2) and y not in (y1, y2) and z not in (z1, z2)) else b

SOFT = ('air', 'short_grass', 'tall_grass', 'fern', 'pink_petals', 'moss_carpet', 'poppy', 'dandelion', 'cornflower', 'oxeye_daisy',
        'azure_bluet', 'allium', 'lily_of_the_valley', 'blue_orchid', 'red_tulip', 'white_tulip', 'pink_tulip', 'orange_tulip', 'light')


def solid_above(x, z, y0=1, y1=12):
    return any(blocks.get((x, y, z), 'air') not in SOFT for y in range(y0, y1 + 1))


def ground(x, z):
    return blocks.get((x, 0, z), 'air')


def tree_parts(x0, z0, x1, z1):
    """範囲に入っている木（幹・葉）を、つながった全体ごと返す（はみ出した葉が浮かないように）。"""
    seen, out = set(), set()
    seeds = [(x, y, z) for (x, y, z), b in blocks.items() if x0 <= x <= x1 and z0 <= z <= z1 and y >= 1 and ('leaves' in b or '_log' in b)]
    for s in seeds:
        if s in seen:
            continue
        stack = [s]
        while stack:
            c = stack.pop()
            if c in seen:
                continue
            seen.add(c)
            b = blocks.get(c, 'air')
            if not ('leaves' in b or '_log' in b):
                continue
            out.add(c)
            x, y, z = c
            for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
                stack.append((x + d[0], y + d[1], z + d[2]))
    return out


def conflicts(x0, z0, x1, z1, label):
    bad = sorted({(x, z) for x in range(x0, x1 + 1) for z in range(z0, z1 + 1) if solid_above(x, z)
                  and not any('leaves' in blocks.get((x, y, z), '') or '_log' in blocks.get((x, y, z), '') for y in range(1, 13))})
    if bad:
        print(f'[{label}] 木以外の物がある: {bad[:12]}{"..." if len(bad) > 12 else ""}')
    return bad


L = [HEAD, f'# 練習場の仕上げ（版 {VERSION}）。garden/wait から、練習場の原点（0 64 0）で align xyz して実行', 'kill @e[tag=oa.practice_garden,distance=..100]']
TXT = []   # 看板の text_display（最後にまとめて）


def text(x, y, z, title, body, color='gold', scale=0.9):
    extra = [{"text": title + ("\n" if body else ""), "color": color, "bold": True}]
    if body:
        extra.append({"text": body, "color": "white"})
    import json
    j = json.dumps({"text": "", "extra": extra}, ensure_ascii=False)
    TXT.append(f'summon minecraft:text_display ~{x} ~{y} ~{z} {{Tags:["oa.practice_garden","oa.practice_landmark"],text:{j},billboard:"center",line_width:220,'
               f'background:1426063360,shadow:1b,view_range:1.0f,transformation:{{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[{scale}f,{scale}f,{scale}f]}}}}')


def clear_trees(x0, z0, x1, z1):
    parts = tree_parts(x0, z0, x1, z1)
    for (x, y, z) in sorted(parts):
        L.append(f'setblock ~{x} ~{y} ~{z} minecraft:air')
        blocks[(x, y, z)] = 'air'
    return len(parts)


# ---------------------------------------------------------------- 1. 激流の水場（西）
PX0, PZ0, PX1, PZ1 = -42, -6, -33, 6
conflicts(PX0 - 1, PZ0 - 1, PX1 + 1, PZ1 + 1, '水場')
L.append('# 激流の水場（ぴちぴちの激流・水中の動きの練習）。深さ5、縁は y=0')
n = clear_trees(PX0 - 2, PZ0 - 2, PX1 + 2, PZ1 + 2)
L.append(f'fill ~{PX0 - 1} ~1 ~{PZ0 - 1} ~{PX1 + 1} ~6 ~{PZ1 + 1} minecraft:air')
L.append(f'fill ~{PX0 - 1} ~-5 ~{PZ0 - 1} ~{PX1 + 1} ~0 ~{PZ1 + 1} minecraft:smooth_stone')
L.append(f'fill ~{PX0} ~-5 ~{PZ0} ~{PX1} ~-5 ~{PZ1} minecraft:prismarine_bricks')
L.append(f'fill ~{PX0} ~-4 ~{PZ0} ~{PX1} ~0 ~{PZ1} minecraft:water')
L.append(f'fill ~{PX0 - 1} ~0 ~{PZ0 - 1} ~{PX1 + 1} ~0 ~{PZ0 - 1} minecraft:polished_andesite')
L.append(f'fill ~{PX0 - 1} ~0 ~{PZ1 + 1} ~{PX1 + 1} ~0 ~{PZ1 + 1} minecraft:polished_andesite')
L.append(f'fill ~{PX0 - 1} ~0 ~{PZ0} ~{PX0 - 1} ~0 ~{PZ1} minecraft:polished_andesite')
L.append(f'fill ~{PX1 + 1} ~0 ~{PZ0} ~{PX1 + 1} ~0 ~{PZ1} minecraft:polished_andesite')
for (x, z) in ((PX0 - 1, PZ0 - 1), (PX1 + 1, PZ0 - 1), (PX0 - 1, PZ1 + 1), (PX1 + 1, PZ1 + 1)):
    L.append(f'setblock ~{x} ~1 ~{z} minecraft:lantern')
# 水底の明かり（シーランタン）
for x in range(PX0 + 2, PX1, 4):
    for z in range(PZ0 + 2, PZ1, 4):
        L.append(f'setblock ~{x} ~-5 ~{z} minecraft:sea_lantern')
text((PX0 + PX1) / 2 + 0.5, 3.2, PZ0 - 1.5, '激流の水場', '水の中で長押しして離すと激流（ぴちぴち）。\n雨の日は外でも使える')
for x in range(PX0, PX1 + 1):
    for z in range(PZ0, PZ1 + 1):
        blocks[(x, 0, z)] = 'water'
for x in range(PX0 - 1, PX1 + 2):
    for z in range(PZ0 - 1, PZ1 + 2):
        for y in range(1, 7):
            blocks.setdefault((x, y, z), 'air')
            if blocks[(x, y, z)] != 'lantern':
                blocks[(x, y, z)] = 'air'

# ---------------------------------------------------------------- 2. 模擬戦の闘技場（北）
AX0, AZ0, AX1, AZ1 = -26, -46, -10, -30
conflicts(AX0, AZ0, AX1, AZ1, '闘技場')
L.append('# 模擬戦の闘技場（遮蔽物・段差のある 17×17）。床は y=0')
clear_trees(AX0 - 1, AZ0 - 1, AX1 + 1, AZ1 + 1)
L.append(f'fill ~{AX0} ~1 ~{AZ0} ~{AX1} ~8 ~{AZ1} minecraft:air')
L.append(f'fill ~{AX0} ~0 ~{AZ0} ~{AX1} ~0 ~{AZ1} minecraft:polished_andesite')
L.append(f'fill ~{AX0 + 1} ~0 ~{AZ0 + 1} ~{AX1 - 1} ~0 ~{AZ1 - 1} minecraft:stone_bricks')
L.append(f'fill ~{AX0 + 2} ~0 ~{AZ0 + 2} ~{AX1 - 2} ~0 ~{AZ1 - 2} minecraft:polished_andesite')
L.append(f'fill ~{AX0 + 3} ~0 ~{AZ0 + 3} ~{AX1 - 3} ~0 ~{AZ1 - 3} minecraft:smooth_stone')
cx, cz = (AX0 + AX1) // 2, (AZ0 + AZ1) // 2
# 中央の台（高さ1、上に登れる）
L.append(f'fill ~{cx - 1} ~1 ~{cz - 1} ~{cx + 1} ~1 ~{cz + 1} minecraft:chiseled_stone_bricks')
# 四隅の柱（高さ3、隠れられる）と上の灯り
for dx in (-5, 4):
    for dz in (-5, 4):
        L.append(f'fill ~{cx + dx} ~1 ~{cz + dz} ~{cx + dx + 1} ~3 ~{cz + dz + 1} minecraft:stone_bricks')
        L.append(f'setblock ~{cx + dx} ~4 ~{cz + dz} minecraft:lantern')
# 腰の高さの遮蔽物（高さ1、跳んで越えられる）
for (x0, z0, x1, z1) in ((cx - 1, cz - 6, cx + 1, cz - 6), (cx - 1, cz + 6, cx + 1, cz + 6), (cx - 6, cz - 1, cx - 6, cz + 1), (cx + 6, cz - 1, cx + 6, cz + 1)):
    L.append(f'fill ~{x0} ~1 ~{z0} ~{x1} ~1 ~{z1} minecraft:mossy_stone_bricks')
# 外周の角に低い灯籠
for (x, z) in ((AX0, AZ0), (AX1, AZ0), (AX0, AZ1), (AX1, AZ1)):
    L.append(f'setblock ~{x} ~1 ~{z} minecraft:stone_brick_wall')
    L.append(f'setblock ~{x} ~2 ~{z} minecraft:lantern')
text(cx + 0.5, 3.2, AZ1 + 1.5, '模擬戦の闘技場', 'メニューの「模擬戦」で\n練習中の人と対戦できる')
for x in range(AX0, AX1 + 1):
    for z in range(AZ0, AZ1 + 1):
        for y in range(1, 9):
            blocks[(x, y, z)] = 'stone' if y <= 4 else 'air'   # 花・明かりを置かない

# ---------------------------------------------------------------- 3. 入口の移動ボタンと案内図
WARP = [  # (名前, 説明, 行き先 x y z yaw, 色)
    ('練習ダミー', '防具ごとの標的', '14.5 65 10.5 180'),
    ('吹き飛ぶ標的', 'ノックバック', '20.5 65 -28.5 180'),
    ('射程レーン', '5〜40m・高さ', '-44.5 65 41.5 -90'),
    ('激流の水場', 'ぴちぴち', f'{PX1 + 2.5} 65 0.5 90'),
    ('闘技場', '模擬戦', f'{cx + 0.5} 65 {AZ1 + 2.5} 180'),
]
ZW = 34
xs = [-15, -13, -11, -9, -7]
conflicts(xs[0] - 1, ZW - 1, xs[-1] + 1, ZW + 1, '移動ボタン')
clear_trees(xs[0] - 1, ZW - 1, xs[-1] + 1, ZW + 1)
L.append('# 入口の移動ボタン（入口のすぐ西。押すとその場所へ）')
L.append(f'fill ~{xs[0] - 1} ~1 ~{ZW - 1} ~{xs[-1] + 1} ~4 ~{ZW + 1} minecraft:air')
L.append(f'fill ~{xs[0] - 1} ~0 ~{ZW - 1} ~{xs[-1] + 1} ~0 ~{ZW + 1} minecraft:polished_andesite')
for i, ((name, sub, dest), x) in enumerate(zip(WARP, xs)):
    L.append(f'setblock ~{x} ~1 ~{ZW} minecraft:chiseled_stone_bricks')
    L.append(f'setblock ~{x} ~2 ~{ZW} minecraft:stone_button[face=floor,facing=south]')
    L.append(f'summon minecraft:marker ~{x}.5 ~2 ~{ZW}.5 {{Tags:["oa.physical_button","oa.button_practice","oa.practice_garden"],data:{{action:"practice/garden/go_{i}"}}}}')
    text(f'{x}.5', 2.85, f'{ZW}.5', name, '', color='aqua', scale=0.55)
    sx, sy, sz, yaw = dest.split()
    W = OUT / f'go_{i}.mcfunction'
    W.parent.mkdir(parents=True, exist_ok=True)
    W.write_text('\n'.join([HEAD, f'# 入口の移動ボタン：{name}へ',
                            'execute unless entity @s[tag=oa.practice] run return 0',
                            'execute unless dimension oa:practice run return 0',
                            f'tp @s {sx} {sy} {sz} {yaw} 0',
                            'playsound minecraft:entity.enderman.teleport player @s ~ ~ ~ 0.6 1.3']) + '\n', encoding='utf8', newline='\n')
text(f'{(xs[0] + xs[-1]) // 2}.5', 3.8, f'{ZW}.5', '移動', 'ボタンを押すとその場所へ', scale=0.7)
# 案内図（入口の東）
text(8.5, 3.2, 34.5, '練習場の案内', '北：武器の台座・練習ダミー\n北東：吹き飛ぶ標的\n北西：闘技場（模擬戦）\n西：激流の水場・池\n南：射程レーン\n手前：操作盤（昼夜・天候）', scale=0.8)

# ---------------------------------------------------------------- 4. 道（草だけを道に）
L.append('# 新しいエリアへの道（草だけを土の道に）')
for (x0, z0, x1, z1) in ((PX1 + 2, -1, -30, 1), (cx - 1, AZ1 + 1, cx + 1, -24)):
    L.append(f'fill ~{min(x0, x1)} ~0 ~{min(z0, z1)} ~{max(x0, x1)} ~0 ~{max(z0, z1)} minecraft:dirt_path replace minecraft:grass_block')
    for x in range(min(x0, x1), max(x0, x1) + 1):
        for z in range(min(z0, z1), max(z0, z1) + 1):
            if ground(x, z) == 'grass_block':
                blocks[(x, 0, z)] = 'dirt_path'

# ---------------------------------------------------------------- 5. 外周の生垣
L.append('# 外周の石垣を生垣に（高さは同じ2）')
for args in ('~-50 ~1 ~-50 ~49 ~2 ~-50', '~-50 ~1 ~49 ~49 ~2 ~49', '~-50 ~1 ~-49 ~-50 ~2 ~48', '~49 ~1 ~-49 ~49 ~2 ~48'):
    L.append(f'fill {args} minecraft:azalea_leaves[persistent=true] replace minecraft:mossy_stone_brick_wall')
for i in range(-45, 46, 15):
    for (x, z) in ((i, -50), (i, 49), (-50, i), (49, i)):
        L.append(f'setblock ~{x} ~1 ~{z} minecraft:flowering_azalea_leaves[persistent=true]')

# ---------------------------------------------------------------- 6. 花と夜の明かり（空いた草地だけ）
rnd = random.Random(VERSION)
FLOWERS = ['poppy', 'dandelion', 'cornflower', 'oxeye_daisy', 'azure_bluet', 'allium', 'pink_tulip', 'white_tulip', 'lily_of_the_valley']
nf = nl = 0
L.append('# 花（空いた草地に少しずつ）と、夜でも見える明かり（見えない光のブロック）')
for x in range(-48, 48):
    for z in range(-48, 48):
        if ground(x, z) != 'grass_block' or solid_above(x, z, 1, 3) or blocks.get((x, 1, z), 'air') != 'air':
            continue
        near = any(solid_above(x + dx, z + dz, 1, 2) for dx in (-1, 0, 1) for dz in (-1, 0, 1) if (dx or dz))
        if (x % 8 == 0 and z % 8 == 4) and not near:
            L.append(f'setblock ~{x} ~2 ~{z} minecraft:light[level=12] keep')
            nl += 1
        elif not near and rnd.random() < 0.035:
            L.append(f'setblock ~{x} ~1 ~{z} minecraft:{rnd.choice(FLOWERS)} keep')
            nf += 1
print(f'花 {nf}・明かり {nl}')

L += TXT
L.append(f'data modify storage oa:practice garden set value {VERSION}')
L.append('tellraw @a[tag=br.admin] {text:"[練習場] 仕上げ（水場・闘技場・移動ボタン・生垣など）を置きました",color:"green"}')
OUT.mkdir(parents=True, exist_ok=True)
(OUT / 'build.mcfunction').write_text('\n'.join(L) + '\n', encoding='utf8', newline='\n')
(OUT / 'update.mcfunction').write_text('\n'.join([
    HEAD, '# 練習場に人がいて、仕上げの版が違うとき（practice/tick から）。範囲を読み込んでから置く',
    'execute if data storage oa:practice {building:1b} run return 0',
    'execute if data storage oa:practice {garden_wait:1b} run return 0',
    'data modify storage oa:practice garden_wait set value 1b',
    'execute in oa:practice run forceload add -50 -50 49 49',
    'schedule function oa:practice/garden/wait 2t replace']) + '\n', encoding='utf8', newline='\n')
corners = [(-50, -50), (49, -50), (-50, 49), (49, 49), (0, 0)]
(OUT / 'wait.mcfunction').write_text('\n'.join([HEAD] + [
    f'execute in oa:practice unless loaded {x} 64 {z} run return run schedule function oa:practice/garden/wait 2t replace' for x, z in corners] + [
    'execute in oa:practice positioned 0 64 0 align xyz run function oa:practice/garden/build',
    'data remove storage oa:practice garden_wait',
    'execute in oa:practice run forceload remove -50 -50 49 49']) + '\n', encoding='utf8', newline='\n')
print('lines', len(L))
