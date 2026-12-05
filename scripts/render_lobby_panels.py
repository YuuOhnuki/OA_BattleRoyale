#!/usr/bin/env python3
"""1.9.306: ロビーの地図パネル（リソースパックの br_lobby_map*.png、512×512）を、生成した会場のモデルから描く。
使い方: py -3 scripts/render_lobby_panels.py <データパックのルート> <リソースパックのルート> [キー…]
入力：source/map_<key>_target.npz と、地点の一覧（MAP_MANIFEST.json／MAP_<KEY>_MANIFEST.json の pois）。
絵の範囲は会場の遊べる範囲（-200.5〜200.5、右＝東 +x、下＝南 +z）で、プラグインの試合中の地図（MatchMapService）と同じ。
大きな地点・中くらいの地点の名前を載せる。生成し直したら、このスクリプトでパネルも描き直す（会場とパネルを一致させる）。"""
import sys, json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mapkit as mk

ROOT, RP = sys.argv[1], sys.argv[2]
KEYS = sys.argv[3:] or ['br', 'nether', 'cave', 'sky', 'end']
OUT = {'br': 'br_lobby_map.png', 'nether': 'br_lobby_map_nether.png', 'cave': 'br_lobby_map_cave.png', 'sky': 'br_lobby_map_sky.png', 'end': 'br_lobby_map_end.png'}
VOID = {'br': (40, 50, 40), 'nether': (60, 20, 14), 'cave': (26, 24, 24), 'sky': (92, 140, 196), 'end': (18, 10, 26)}
EXTRA = {'grass_block': (104, 160, 72), 'crimson_nylium': (150, 30, 40), 'warped_nylium': (30, 130, 120), 'netherrack': (112, 46, 44), 'nether_wart_block': (130, 20, 24),
         'warped_wart_block': (20, 120, 110), 'soul_sand': (90, 70, 56), 'soul_soil': (80, 62, 50), 'basalt': (80, 80, 86), 'blackstone': (44, 40, 46), 'magma_block': (150, 70, 20),
         'polished_blackstone': (52, 48, 54), 'end_stone': (220, 222, 160), 'end_stone_bricks': (210, 212, 150), 'purpur': (168, 120, 168), 'obsidian': (24, 18, 36),
         'crying_obsidian': (60, 20, 90), 'water': (54, 98, 196), 'lava': (230, 110, 20), 'sand': (220, 206, 150), 'snow_block': (240, 244, 250), 'calcite': (220, 220, 214),
         'amethyst': (154, 102, 210), 'moss_block': (88, 140, 52), 'deepslate': (70, 70, 76), 'sculk': (16, 40, 50), 'dripstone_block': (134, 106, 90), 'white_concrete': (220, 222, 224),
         'copper': (190, 110, 80), 'iron_block': (200, 200, 200), 'stone_bricks': (130, 130, 130), 'polished_andesite': (140, 142, 142), 'gray_concrete': (70, 74, 78)}
font = ImageFont.truetype('C:/Windows/Fonts/YuGothB.ttc', 15)

def col(name, cache={}):
    if name in cache: return cache[name]
    n = name.split('[')[0].replace('minecraft:', '')
    c = None
    for k, v in EXTRA.items():
        if k == n: c = v; break
    if c is None:
        for k, v in EXTRA.items():
            if k in n: c = v; break
    if c is None: c = mk.color_of(name)
    cache[name] = c; return c

def surface(g, pal, cave):
    """各列の見える面（ブロックの番号と y の添字）。天井のある地下は、天井の下の最初の床。"""
    N, _, NY = g.shape
    skip = np.array([p == 'minecraft:air' or 'glass' in p or p == 'minecraft:barrier' or 'wool' in p and not cave or 'chain' in p for p in pal])
    S = skip[g]
    idx = np.full((N, N), -1); blk = np.zeros((N, N), int)
    if not cave:
        for yi in range(NY - 1, -1, -1):
            m = (idx < 0) & ~S[:, :, yi]
            idx[m] = yi; blk[m] = g[:, :, yi][m]
    else:
        air = np.array([p == 'minecraft:air' for p in pal])[g]
        seen_air = np.zeros((N, N), bool)
        for yi in range(NY - 2, -1, -1):
            seen_air |= air[:, :, yi + 1]
            m = (idx < 0) & seen_air & ~air[:, :, yi] & air[:, :, yi + 1]
            idx[m] = yi; blk[m] = g[:, :, yi][m]
    return idx, blk

for key in KEYS:
    d = np.load(f"{ROOT}/source/map_{key}_target.npz")
    g, pal = d['grid'], [str(p) for p in d['palette']]
    N = g.shape[0]; OFF = N // 2
    idx, blk = surface(g, pal, key == 'cave')
    img = Image.new('RGB', (512, 512), VOID[key]); px = img.load()
    for py in range(512):
        for pxx in range(512):
            wx = int(math.floor(-200.5 + (pxx + 0.5) * 401 / 512)); wz = int(math.floor(-200.5 + (py + 0.5) * 401 / 512))
            xi, zi = wx + OFF, wz + OFF
            if idx[xi, zi] < 0: continue
            c = col(pal[blk[xi, zi]])
            # 陰影（北西が低ければ明るく）
            h = idx[xi, zi]; hn = idx[max(0, xi - 1), max(0, zi - 1)]
            sh = 1.0 + max(-0.25, min(0.25, (h - hn) * 0.06)) if hn >= 0 else 1.0
            if key in ('sky', 'end') and False: pass
            px[pxx, py] = tuple(int(max(0, min(255, v * sh))) for v in c)
    im = img.convert('RGBA'); dr = ImageDraw.Draw(im)
    dr.rectangle([0, 0, 511, 511], outline=(20, 20, 24, 255), width=3)
    man = json.load(open(f"{ROOT}/{'MAP_MANIFEST.json' if key == 'br' else f'MAP_{key.upper()}_MANIFEST.json'}", encoding='utf-8'))
    # 1.9.307：名前はランドマーク（試合中の地図と同じ地点）だけ。役割で色分け（金＝チェストが多い、水色＝鉱石が多い）
    roles = {r[2]: r[3] for r in man.get('roles', [])}
    lms = man.get('landmarks') or [(x, z, n) for (x, z, n, sz) in man.get('pois', []) if sz == 'large']
    COLORS = {'chest': (255, 214, 90, 255), 'ore': (120, 220, 255, 255), '': (240, 240, 240, 255)}
    boxes = []
    for (x, z, name) in lms:
        role = roles.get(name, '')
        cx = (x + 200.5) * 512 / 401; cz = (z + 200.5) * 512 / 401
        w = dr.textlength(name, font=font) + 10; hgt = 20
        bx = [cx - w / 2, cz - hgt / 2, cx + w / 2, cz + hgt / 2]
        bx = [max(2, min(510 - w, bx[0])), max(2, min(466, bx[1]))]; bx = [bx[0], bx[1], bx[0] + w, bx[1] + hgt]
        if any(not (bx[2] < b[0] or b[2] < bx[0] or bx[3] < b[1] or b[3] < bx[1]) for b in boxes): continue
        boxes.append(bx)
        dr.rounded_rectangle(bx, 5, fill=(24, 22, 30, 210))
        dr.text(((bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2), name, font=font, fill=COLORS.get(role, COLORS['']), anchor='mm')
    # 凡例
    leg = [('チェストが多い', COLORS['chest']), ('鉱石が多い', COLORS['ore'])]
    lx = 8
    dr.rounded_rectangle([4, 486, 4 + sum(dr.textlength(t, font=font) + 26 for t, _ in leg) + 4, 508], 5, fill=(24, 22, 30, 210))
    for t, c in leg:
        dr.rectangle([lx + 2, 491, lx + 14, 503], fill=c); dr.text((lx + 18, 497), t, font=font, fill=(240, 240, 240, 255), anchor='lm')
        lx += dr.textlength(t, font=font) + 26
    path = f"{RP}/assets/oa/textures/item/{OUT[key]}"
    im.convert('RGB').save(path)
    print(key, '->', path, len(boxes), 'labels')
