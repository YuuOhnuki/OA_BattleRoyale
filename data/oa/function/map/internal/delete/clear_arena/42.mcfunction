# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-120 0 ~-40 ~-81 19 ~-1 minecraft:air
fill ~-120 20 ~-40 ~-81 39 ~-1 minecraft:air
fill ~-120 40 ~-40 ~-81 59 ~-1 minecraft:air
fill ~-120 60 ~-40 ~-81 79 ~-1 minecraft:air
fill ~-120 80 ~-40 ~-81 99 ~-1 minecraft:air
fill ~-120 100 ~-40 ~-81 119 ~-1 minecraft:air
fill ~-120 120 ~-40 ~-81 139 ~-1 minecraft:air
fill ~-120 140 ~-40 ~-81 159 ~-1 minecraft:air
fill ~-120 160 ~-40 ~-81 160 ~-1 minecraft:air
execute positioned ~-120 0 ~-40 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-40 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-40 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-40 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-40 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-40 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-40 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-40 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
