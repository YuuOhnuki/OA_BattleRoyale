# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-80 0 ~-120 ~-41 19 ~-81 minecraft:air
fill ~-80 20 ~-120 ~-41 39 ~-81 minecraft:air
fill ~-80 40 ~-120 ~-41 59 ~-81 minecraft:air
fill ~-80 60 ~-120 ~-41 79 ~-81 minecraft:air
fill ~-80 80 ~-120 ~-41 99 ~-81 minecraft:air
fill ~-80 100 ~-120 ~-41 119 ~-81 minecraft:air
fill ~-80 120 ~-120 ~-41 139 ~-81 minecraft:air
fill ~-80 140 ~-120 ~-41 159 ~-81 minecraft:air
fill ~-80 160 ~-120 ~-41 160 ~-81 minecraft:air
execute positioned ~-80 0 ~-120 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-120 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-120 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-120 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-120 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-120 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-120 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-120 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
