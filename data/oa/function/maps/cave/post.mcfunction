# 生成: scripts/build_map_cave.py（直接編集しない）。洞窟会場の生成完了後に呼ばれる（開始地点の登録）
data modify storage oa:spawn_points dim set value "oa:br_cave"
data modify storage oa:spawn_points points set value [{x:31.5d,y:51.0d,z:80.5d},{x:156.5d,y:53.0d,z:56.5d},{x:95.5d,y:52.0d,z:-36.5d},{x:-17.5d,y:50.0d,z:-74.5d},{x:50.5d,y:52.0d,z:45.5d},{x:116.5d,y:54.0d,z:48.5d},{x:-158.5d,y:50.0d,z:49.5d},{x:-158.5d,y:51.0d,z:-35.5d},{x:91.5d,y:51.0d,z:137.5d},{x:92.5d,y:54.0d,z:49.5d},{x:-121.5d,y:50.0d,z:14.5d},{x:-66.5d,y:47.0d,z:-108.5d},{x:77.5d,y:51.0d,z:-125.5d},{x:160.5d,y:51.0d,z:-45.5d},{x:80.5d,y:52.0d,z:119.5d},{x:74.5d,y:52.0d,z:-27.5d},{x:-96.5d,y:50.0d,z:40.5d},{x:154.5d,y:52.0d,z:5.5d},{x:97.5d,y:51.0d,z:117.5d},{x:-16.5d,y:49.0d,z:80.5d},{x:134.5d,y:54.0d,z:10.5d},{x:106.5d,y:53.0d,z:-23.5d},{x:-58.5d,y:47.0d,z:-79.5d},{x:69.5d,y:51.0d,z:-101.5d},{x:117.5d,y:51.0d,z:-99.5d},{x:-75.5d,y:49.0d,z:-68.5d},{x:77.5d,y:51.0d,z:7.5d},{x:-37.5d,y:50.0d,z:-166.5d},{x:-2.5d,y:49.0d,z:-165.5d},{x:-75.5d,y:52.0d,z:32.5d},{x:94.5d,y:51.0d,z:-83.5d},{x:-55.5d,y:52.0d,z:137.5d},{x:120.5d,y:54.0d,z:22.5d},{x:139.5d,y:54.0d,z:46.5d},{x:18.5d,y:51.0d,z:92.5d},{x:-52.5d,y:49.0d,z:-54.5d},{x:-138.5d,y:50.0d,z:17.5d},{x:-117.5d,y:52.0d,z:102.5d},{x:-73.5d,y:47.0d,z:-91.5d},{x:-92.5d,y:51.0d,z:-34.5d}]
data modify storage oa:maps layout.cave set value []
data modify storage oa:maps layout.cave append value {x:120,z:39,name:"紫水晶の晶洞"}
data modify storage oa:maps layout.cave append value {x:0,z:129,name:"繁茂した洞窟"}
data modify storage oa:maps layout.cave append value {x:-123,z:40,name:"鍾乳洞と地底湖"}
data modify storage oa:maps layout.cave append value {x:-76,z:-104,name:"廃坑とディープダーク"}
data modify storage oa:maps layout.cave append value {x:76,z:-104,name:"古代都市"}
data modify storage oa:maps layout.cave append value {x:0,z:0,name:"地下神殿"}
tellraw @a[tag=br.admin] {text:"洞窟会場の開始地点を40か所登録しました。",color:"green"}
