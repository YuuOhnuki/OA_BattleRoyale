# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~160 0 ~-80 ~200 18 ~-41 minecraft:air
fill ~160 19 ~-80 ~200 37 ~-41 minecraft:air
fill ~160 38 ~-80 ~200 56 ~-41 minecraft:air
fill ~160 57 ~-80 ~200 75 ~-41 minecraft:air
fill ~160 76 ~-80 ~200 94 ~-41 minecraft:air
fill ~160 95 ~-80 ~200 113 ~-41 minecraft:air
fill ~160 114 ~-80 ~200 132 ~-41 minecraft:air
fill ~160 133 ~-80 ~200 151 ~-41 minecraft:air
fill ~160 152 ~-80 ~200 160 ~-41 minecraft:air
execute positioned ~160 0 ~-80 run kill @e[tag=br.chest,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-80 run kill @e[tag=br.ore,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-80 run kill @e[tag=br.matchloot,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-80 run kill @e[tag=br.supply_wait,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-80 run kill @e[tag=br.supply_crate,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-80 run kill @e[tag=oa.gim,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-80 run kill @e[tag=oa.mdeco,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-80 run kill @e[tag=oa.isle,dx=40,dy=160,dz=39]
