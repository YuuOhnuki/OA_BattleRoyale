# 生成: scripts/build_map_br.py（直接編集しない）。生成完了後に呼ばれる（開始地点と地点名の登録）
data modify storage oa:spawn_points dim set value "oa:br"
data modify storage oa:spawn_points points set value [{x:-59.5d,y:84.0d,z:-179.5d},{x:146.5d,y:89.0d,z:181.5d},{x:-184.5d,y:85.0d,z:156.5d},{x:181.5d,y:85.0d,z:-79.5d},{x:-9.5d,y:85.0d,z:56.5d},{x:-184.5d,y:85.0d,z:-34.5d},{x:81.5d,y:104.0d,z:-184.5d},{x:126.5d,y:84.0d,z:46.5d},{x:-54.5d,y:88.0d,z:181.5d},{x:21.5d,y:85.0d,z:-69.5d},{x:-179.5d,y:91.0d,z:-184.5d},{x:-119.5d,y:86.0d,z:56.5d},{x:46.5d,y:85.0d,z:146.5d},{x:-84.5d,y:84.0d,z:-74.5d},{x:96.5d,y:78.0d,z:-39.5d},{x:166.5d,y:104.0d,z:-154.5d},{x:-154.5d,y:89.0d,z:-114.5d},{x:-64.5d,y:85.0d,z:106.5d},{x:56.5d,y:85.0d,z:21.5d},{x:161.5d,y:86.0d,z:111.5d}]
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
