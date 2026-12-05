# 生成: scripts/build_map_cave.py（直接編集しない）。生成完了後に呼ばれる（開始地点と地点名の登録）
data modify storage oa:spawn_points dim set value "oa:br_cave"
data modify storage oa:spawn_points points set value [{x:-168.5d,y:50.0d,z:132.5d},{x:164.5d,y:55.0d,z:-144.5d},{x:156.5d,y:50.0d,z:172.5d},{x:-140.5d,y:63.0d,z:-168.5d},{x:40.5d,y:51.0d,z:8.5d},{x:-8.5d,y:52.0d,z:164.5d},{x:-180.5d,y:53.0d,z:-20.5d},{x:16.5d,y:53.0d,z:-180.5d},{x:184.5d,y:54.0d,z:20.5d},{x:-60.5d,y:51.0d,z:-68.5d},{x:-72.5d,y:51.0d,z:56.5d},{x:84.5d,y:51.0d,z:100.5d},{x:80.5d,y:53.0d,z:-88.5d},{x:-92.5d,y:51.0d,z:176.5d},{x:-60.5d,y:63.0d,z:-152.5d},{x:76.5d,y:51.0d,z:184.5d},{x:-180.5d,y:51.0d,z:-100.5d},{x:-152.5d,y:53.0d,z:56.5d},{x:116.5d,y:52.0d,z:-16.5d},{x:0.5d,y:52.0d,z:88.5d}]
data modify storage oa:maps layout.cave set value []
data modify storage oa:maps layout.cave append value {x:0,z:0,name:"地底の大広場"}
data modify storage oa:maps layout.cave append value {x:-112,z:-98,name:"地底都市"}
data modify storage oa:maps layout.cave append value {x:118,z:-118,name:"紫水晶の晶洞"}
data modify storage oa:maps layout.cave append value {x:145,z:30,name:"廃坑"}
data modify storage oa:maps layout.cave append value {x:98,z:136,name:"地底湖"}
data modify storage oa:maps layout.cave append value {x:-118,z:118,name:"古代遺跡"}
data modify storage oa:maps layout.cave append value {x:6,z:-152,name:"地底鉄道の駅"}
data modify storage oa:maps layout.cave append value {x:-160,z:16,name:"鍾乳洞"}
data modify storage oa:maps layout.cave append value {x:4,z:160,name:"繁茂した洞窟"}
tellraw @a[tag=br.admin] {text:"地下会場の開始地点を20か所登録しました。",color:"green"}
