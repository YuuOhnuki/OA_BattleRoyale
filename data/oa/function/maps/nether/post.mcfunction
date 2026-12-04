# 生成: scripts/build_map_nether.py（直接編集しない）。生成完了後に呼ばれる（開始地点と地点名の登録）
data modify storage oa:spawn_points dim set value "oa:br_nether"
data modify storage oa:spawn_points points set value [{x:114.5d,y:80.0d,z:2.5d},{x:107.5d,y:80.0d,z:20.5d},{x:133.5d,y:82.0d,z:40.5d},{x:143.5d,y:81.0d,z:51.5d},{x:105.5d,y:81.0d,z:65.5d},{x:87.5d,y:81.0d,z:69.5d},{x:117.5d,y:81.0d,z:107.5d},{x:71.5d,y:81.0d,z:98.5d},{x:71.5d,y:83.0d,z:141.5d},{x:58.5d,y:82.0d,z:119.5d},{x:40.5d,y:81.0d,z:140.5d},{x:20.5d,y:80.0d,z:113.5d},{x:-1.5d,y:78.0d,z:151.5d},{x:-11.5d,y:79.0d,z:112.5d},{x:-36.5d,y:80.0d,z:155.5d},{x:-44.5d,y:80.0d,z:125.5d},{x:-81.5d,y:80.0d,z:127.5d},{x:-66.5d,y:81.0d,z:87.5d},{x:-107.5d,y:81.0d,z:118.5d},{x:-112.5d,y:80.0d,z:88.5d},{x:-111.5d,y:81.0d,z:63.5d},{x:-119.5d,y:81.0d,z:46.5d},{x:-146.5d,y:81.0d,z:46.5d},{x:-120.5d,y:81.0d,z:12.5d},{x:-106.5d,y:81.0d,z:5.5d},{x:-131.5d,y:81.0d,z:-20.5d},{x:-125.5d,y:81.0d,z:-35.5d},{x:-148.5d,y:81.0d,z:-69.5d},{x:-100.5d,y:80.0d,z:-64.5d},{x:-84.5d,y:80.0d,z:-69.5d},{x:-87.5d,y:81.0d,z:-87.5d},{x:-72.5d,y:80.0d,z:-93.5d},{x:-68.5d,y:80.0d,z:-120.5d},{x:-49.5d,y:80.0d,z:-137.5d},{x:-39.5d,y:80.0d,z:-120.5d},{x:-12.5d,y:81.0d,z:-117.5d},{x:1.5d,y:83.0d,z:-159.5d},{x:28.5d,y:81.0d,z:-158.5d},{x:37.5d,y:81.0d,z:-135.5d},{x:51.5d,y:82.0d,z:-138.5d}]
data modify storage oa:maps layout.nether set value []
data modify storage oa:maps layout.nether append value {x:0,z:0,name:"業火の大要塞"}
data modify storage oa:maps layout.nether append value {x:-120,z:-112,name:"黒曜の城"}
data modify storage oa:maps layout.nether append value {x:125,z:-118,name:"玄武岩の峡谷"}
data modify storage oa:maps layout.nether append value {x:-130,z:112,name:"真紅の森"}
data modify storage oa:maps layout.nether append value {x:132,z:118,name:"歪んだ森"}
data modify storage oa:maps layout.nether append value {x:138,z:108,name:"崩れたポータル"}
data modify storage oa:maps layout.nether append value {x:0,z:138,name:"巨人の化石"}
data modify storage oa:maps layout.nether append value {x:-150,z:4,name:"崩れた大橋"}
data modify storage oa:maps layout.nether append value {x:0,z:-142,name:"地獄の祭壇"}
data modify storage oa:maps layout.nether append value {x:150,z:12,name:"ピグリンの集落"}
data modify storage oa:maps layout.nether append value {x:-60,z:-60,name:"砦の廃墟"}
data modify storage oa:maps layout.nether append value {x:60,z:60,name:"砦の廃墟"}
data modify storage oa:maps layout.nether append value {x:-70,z:50,name:"砦の廃墟"}
data modify storage oa:maps layout.nether append value {x:70,z:-55,name:"砦の廃墟"}
data modify storage oa:maps layout.nether append value {x:-100,z:-10,name:"砦の廃墟"}
data modify storage oa:maps layout.nether append value {x:95,z:40,name:"砦の廃墟"}
data modify storage oa:maps layout.nether append value {x:40,z:-100,name:"砦の廃墟"}
data modify storage oa:maps layout.nether append value {x:-150,z:-60,name:"見張りの塔"}
data modify storage oa:maps layout.nether append value {x:150,z:-50,name:"見張りの塔"}
data modify storage oa:maps layout.nether append value {x:-60,z:160,name:"見張りの塔"}
data modify storage oa:maps layout.nether append value {x:60,z:165,name:"見張りの塔"}
data modify storage oa:maps layout.nether append value {x:-90,z:-160,name:"見張りの塔"}
tellraw @a[tag=br.admin] {text:"ネザー会場の開始地点を40か所登録しました。",color:"green"}
