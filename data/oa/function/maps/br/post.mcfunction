# 生成: scripts/build_map_br.py（直接編集しない）。生成完了後に呼ばれる（開始地点と地点名の登録）
data modify storage oa:spawn_points dim set value "oa:br"
data modify storage oa:spawn_points points set value [{x:-154.5d,y:93.0d,z:-174.5d},{x:181.5d,y:86.0d,z:156.5d},{x:-184.5d,y:80.0d,z:176.5d},{x:166.5d,y:104.0d,z:-159.5d},{x:-9.5d,y:85.0d,z:56.5d},{x:-179.5d,y:85.0d,z:-4.5d},{x:6.5d,y:84.0d,z:-114.5d},{x:156.5d,y:85.0d,z:1.5d},{x:41.5d,y:86.0d,z:181.5d},{x:-74.5d,y:81.0d,z:151.5d},{x:-99.5d,y:84.0d,z:-79.5d},{x:96.5d,y:85.0d,z:91.5d},{x:101.5d,y:85.0d,z:-84.5d},{x:71.5d,y:99.0d,z:-184.5d},{x:-59.5d,y:85.0d,z:-184.5d},{x:-139.5d,y:86.0d,z:81.5d},{x:-84.5d,y:85.0d,z:11.5d},{x:71.5d,y:85.0d,z:6.5d},{x:-184.5d,y:85.0d,z:-99.5d},{x:181.5d,y:85.0d,z:-79.5d}]
data modify storage oa:maps layout.br set value []
data modify storage oa:maps layout.br append value {x:0,z:-82,name:"駅"}
data modify storage oa:maps layout.br append value {x:0,z:0,name:"中央市街地"}
data modify storage oa:maps layout.br append value {x:140,z:-160,name:"ダムと貯水池"}
data modify storage oa:maps layout.br append value {x:155,z:-20,name:"工業地区"}
data modify storage oa:maps layout.br append value {x:-150,z:-5,name:"農村"}
data modify storage oa:maps layout.br append value {x:-130,z:96,name:"住宅街"}
data modify storage oa:maps layout.br append value {x:96,z:172,name:"南の集落"}
data modify storage oa:maps layout.br append value {x:-150,z:-150,name:"森林公園"}
data modify storage oa:maps layout.br append value {x:-25,z:175,name:"南の牧場"}
tellraw @a[tag=br.admin] {text:"地上の開始地点を20か所登録しました。",color:"green"}
