# 生成: scripts/build_map_float.py end（直接編集しない）。今の組み合わせの地点名を storage oa:maps layout.end に書く（地図・補給の場所名・プラグインが読む）
data modify storage oa:maps layout.end set value []
data modify storage oa:maps layout.end append value {x:0,z:0,name:"竜の祭壇"}
data modify storage oa:maps layout.end append value {x:150,z:150,name:"南東の浮岩"}
data modify storage oa:maps layout.end append value {x:-150,z:150,name:"南西の浮岩"}
data modify storage oa:maps layout.end append value {x:-150,z:-150,name:"北西の浮岩"}
data modify storage oa:maps layout.end append value {x:150,z:-150,name:"北東の浮岩"}
execute if score #sv0 oa.map2 matches 0 run data modify storage oa:maps layout.end append value {x:120,z:10,name:"コーラスの林"}
execute if score #sv0 oa.map2 matches 1 run data modify storage oa:maps layout.end append value {x:120,z:10,name:"真珠の遺跡"}
execute if score #sv0 oa.map2 matches 2 run data modify storage oa:maps layout.end append value {x:120,z:10,name:"塔街"}
execute if score #sv1 oa.map2 matches 0 run data modify storage oa:maps layout.end append value {x:83,z:85,name:"地底回廊"}
execute if score #sv1 oa.map2 matches 1 run data modify storage oa:maps layout.end append value {x:83,z:85,name:"記憶の書庫"}
execute if score #sv1 oa.map2 matches 2 run data modify storage oa:maps layout.end append value {x:83,z:85,name:"結晶の洞窟"}
execute if score #sv2 oa.map2 matches 0 run data modify storage oa:maps layout.end append value {x:-5,z:118,name:"黒曜石の森"}
execute if score #sv2 oa.map2 matches 1 run data modify storage oa:maps layout.end append value {x:-5,z:118,name:"空間の裂け目"}
execute if score #sv2 oa.map2 matches 2 run data modify storage oa:maps layout.end append value {x:-5,z:118,name:"コーラスの林"}
execute if score #sv3 oa.map2 matches 0 run data modify storage oa:maps layout.end append value {x:-77,z:91,name:"荒野"}
execute if score #sv3 oa.map2 matches 1 run data modify storage oa:maps layout.end append value {x:-77,z:91,name:"崩れたエンドシティ"}
execute if score #sv3 oa.map2 matches 2 run data modify storage oa:maps layout.end append value {x:-77,z:91,name:"地底回廊"}
execute if score #sv4 oa.map2 matches 0 run data modify storage oa:maps layout.end append value {x:-112,z:-7,name:"古代聖堂"}
execute if score #sv4 oa.map2 matches 1 run data modify storage oa:maps layout.end append value {x:-112,z:-7,name:"ガラスのドーム"}
execute if score #sv4 oa.map2 matches 2 run data modify storage oa:maps layout.end append value {x:-112,z:-7,name:"黒曜石の森"}
execute if score #sv5 oa.map2 matches 0 run data modify storage oa:maps layout.end append value {x:-80,z:-79,name:"エンドの塔"}
execute if score #sv5 oa.map2 matches 1 run data modify storage oa:maps layout.end append value {x:-80,z:-79,name:"結晶庭園"}
execute if score #sv5 oa.map2 matches 2 run data modify storage oa:maps layout.end append value {x:-80,z:-79,name:"荒野"}
execute if score #sv6 oa.map2 matches 0 run data modify storage oa:maps layout.end append value {x:3,z:-113,name:"浮遊遺跡"}
execute if score #sv6 oa.map2 matches 1 run data modify storage oa:maps layout.end append value {x:3,z:-113,name:"白い尖塔"}
execute if score #sv6 oa.map2 matches 2 run data modify storage oa:maps layout.end append value {x:3,z:-113,name:"古代聖堂"}
execute if score #sv7 oa.map2 matches 0 run data modify storage oa:maps layout.end append value {x:83,z:-76,name:"真珠の遺跡"}
execute if score #sv7 oa.map2 matches 1 run data modify storage oa:maps layout.end append value {x:83,z:-76,name:"塔街"}
execute if score #sv7 oa.map2 matches 2 run data modify storage oa:maps layout.end append value {x:83,z:-76,name:"エンドの塔"}
data modify storage oa:maps spikes.end set value [{x:32,y:101,z:13},{x:15,y:113,z:35},{x:-13,y:107,z:32},{x:-35,y:117,z:15},{x:-32,y:103,z:-13},{x:-15,y:111,z:-35},{x:13,y:105,z:-32},{x:35,y:115,z:-15},{x:123,y:107,z:25},{x:134,y:101,z:11},{x:-8,y:100,z:133},{x:10,y:108,z:121},{x:-104,y:101,z:0},{x:93,y:108,z:-85}]
