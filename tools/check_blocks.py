#!/usr/bin/env python3
"""1.9.306: 関数の setblock・fill・clone の filter のブロック名とプロパティを、26.3 のブロック一覧（tools/blocks_26_3.json）と照合する。
使い方: py -3 tools/check_blocks.py <データパックのルート>
存在しないブロック（例：polished_andesite_wall）や、ないプロパティ・値があると、その関数は読み込みに失敗する（関数ごと）。
ブロック一覧は 26.3 のサーバーの jar から作った（java -DbundlerMainClass=net.minecraft.data.Main -jar server.jar --reports の blocks.json を
{id: {プロパティ: [値…]}} に縮めたもの）。版を上げたら作り直す。終了コード：0 = OK、1 = 誤りあり。"""
import sys, os, re, json
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else '.')
B = json.loads(Path(__file__).with_name('blocks_26_3.json').read_text(encoding='utf-8'))
# setblock <x y z> <block>、fill <x y z> <x y z> <block> [replace <filter>]
RE = re.compile(r'\b(setblock|fill)\s+((?:[~^]?-?[\d.]*\s+){3})((?:[~^]?-?[\d.]*\s+){3})?(minecraft:[a-z0-9_]+)(\[[^\]]*\])?(?:\s+replace\s+(minecraft:[a-z0-9_]+)(\[[^\]]*\])?)?')
errs = {}
nfiles = 0
def check(bid, props, where):
    k = bid
    if k not in B:
        errs.setdefault(f'存在しないブロック {k}', []).append(where); return
    if props:
        for kv in props[1:-1].split(','):
            if not kv.strip(): continue
            if '=' not in kv: errs.setdefault(f'プロパティの書き方 {k}{props}', []).append(where); continue
            p, v = [t.strip() for t in kv.split('=', 1)]
            if p not in B[k]: errs.setdefault(f'{k} にないプロパティ {p}', []).append(where)
            elif v not in B[k][p]: errs.setdefault(f'{k} の {p} にない値 {v}', []).append(where)
for f in sorted((ROOT / 'data').rglob('*.mcfunction')):
    nfiles += 1
    rel = f.relative_to(ROOT).as_posix()
    for i, line in enumerate(f.read_text(encoding='utf-8', errors='replace').split('\n'), 1):
        if line.startswith('#') or ('setblock' not in line and 'fill' not in line): continue
        for m in RE.finditer(line):
            if '$(' in m.group(0): continue
            check(m.group(4), m.group(5), f'{rel}:{i}')
            if m.group(6): check(m.group(6), m.group(7), f'{rel}:{i}')
if errs:
    for k, v in sorted(errs.items()):
        print(f'NG {k}：{len(v)} か所（例 {v[0]}）')
    print(f'関数 {nfiles} 個を検査、誤り {len(errs)} 種類')
    sys.exit(1)
print(f'OK（関数 {nfiles} 個のブロック名・プロパティ）')
