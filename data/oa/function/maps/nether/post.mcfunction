# 生成: scripts/build_map_nether.py（直接編集しない）。生成完了後に呼ばれる（開始地点と地点名の登録）
data modify storage oa:spawn_points dim set value "oa:br_nether"
data modify storage oa:spawn_points points set value [{x:-179.5d,y:85.0d,z:56.5d},{x:181.5d,y:86.0d,z:-159.5d},{x:151.5d,y:84.0d,z:181.5d},{x:-79.5d,y:84.0d,z:-184.5d},{x:51.5d,y:85.0d,z:-4.5d},{x:-34.5d,y:85.0d,z:181.5d},{x:-184.5d,y:85.0d,z:-89.5d},{x:181.5d,y:85.0d,z:31.5d},{x:46.5d,y:87.0d,z:-139.5d},{x:-164.5d,y:85.0d,z:181.5d},{x:-84.5d,y:85.0d,z:-19.5d},{x:56.5d,y:85.0d,z:116.5d},{x:-64.5d,y:85.0d,z:81.5d},{x:126.5d,y:85.0d,z:-74.5d},{x:-34.5d,y:85.0d,z:-94.5d},{x:141.5d,y:84.0d,z:101.5d},{x:-159.5d,y:85.0d,z:-19.5d},{x:-129.5d,y:86.0d,z:111.5d},{x:111.5d,y:85.0d,z:36.5d},{x:81.5d,y:87.0d,z:181.5d}]
data modify storage oa:maps layout.nether set value []
data modify storage oa:maps layout.nether append value {x:12,z:12,name:"巨大溶岩動力施設"}
data modify storage oa:maps layout.nether append value {x:-28,z:-68,name:"精錬地区"}
data modify storage oa:maps layout.nether append value {x:12,z:70,name:"労働者の居住区"}
data modify storage oa:maps layout.nether append value {x:-150,z:0,name:"物流地区"}
data modify storage oa:maps layout.nether append value {x:150,z:-20,name:"発電地区"}
data modify storage oa:maps layout.nether append value {x:-128,z:-128,name:"巨大火山"}
data modify storage oa:maps layout.nether append value {x:150,z:160,name:"崩壊した工場群"}
data modify storage oa:maps layout.nether append value {x:-140,z:130,name:"真紅の森"}
data modify storage oa:maps layout.nether append value {x:140,z:-140,name:"玄武岩の峡谷"}
tellraw @a[tag=br.admin] {text:"ネザー会場の開始地点を20か所登録しました。",color:"green"}
