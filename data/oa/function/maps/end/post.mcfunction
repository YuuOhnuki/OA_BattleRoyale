# 生成: scripts/build_map_end.py（直接編集しない）。生成完了後に呼ばれる（開始地点と地点名の登録）
data modify storage oa:spawn_points dim set value "oa:br_end"
data modify storage oa:spawn_points points set value [{x:-174.5d,y:79.0d,z:156.5d},{x:181.5d,y:86.0d,z:-159.5d},{x:-184.5d,y:78.0d,z:-184.5d},{x:171.5d,y:84.0d,z:181.5d},{x:-14.5d,y:82.0d,z:-44.5d},{x:1.5d,y:81.0d,z:146.5d},{x:176.5d,y:83.0d,z:11.5d},{x:-184.5d,y:85.0d,z:-14.5d},{x:36.5d,y:82.0d,z:-184.5d},{x:-84.5d,y:80.0d,z:56.5d},{x:-74.5d,y:83.0d,z:-144.5d},{x:61.5d,y:84.0d,z:46.5d},{x:96.5d,y:83.0d,z:-79.5d},{x:91.5d,y:82.0d,z:136.5d},{x:-154.5d,y:83.0d,z:-99.5d},{x:-79.5d,y:83.0d,z:181.5d},{x:176.5d,y:82.0d,z:96.5d},{x:181.5d,y:82.0d,z:-74.5d},{x:-164.5d,y:82.0d,z:71.5d},{x:-99.5d,y:79.0d,z:-19.5d}]
data modify storage oa:maps layout.end set value []
data modify storage oa:maps layout.end append value {x:0,z:0,name:"竜の祭壇"}
data modify storage oa:maps layout.end append value {x:-124,z:-124,name:"異星の都市"}
data modify storage oa:maps layout.end append value {x:126,z:-138,name:"結晶の森"}
data modify storage oa:maps layout.end append value {x:-130,z:120,name:"浮岩の採掘場"}
data modify storage oa:maps layout.end append value {x:122,z:122,name:"裂け目の研究所"}
data modify storage oa:maps layout.end append value {x:-10,z:150,name:"虚空の神殿"}
data modify storage oa:maps layout.end append value {x:150,z:-40,name:"低重力の台地"}
data modify storage oa:maps layout.end append value {x:-30,z:-150,name:"紫の台地"}
data modify storage oa:maps layout.end append value {x:-170,z:-40,name:"発電塔"}
data modify storage oa:maps spikes.end set value [{x:22,y:100,z:9},{x:9,y:108,z:22},{x:-9,y:104,z:22},{x:-22,y:112,z:9},{x:-22,y:102,z:-9},{x:-9,y:110,z:-22},{x:9,y:106,z:-22},{x:22,y:114,z:-9},{x:-36,y:95,z:132},{x:16,y:97,z:132},{x:-36,y:99,z:170},{x:16,y:101,z:170},{x:140,y:98,z:34},{x:160,y:102,z:34},{x:150,y:106,z:50}]
tellraw @a[tag=br.admin] {text:"エンドの開始地点を20か所登録しました。",color:"green"}
