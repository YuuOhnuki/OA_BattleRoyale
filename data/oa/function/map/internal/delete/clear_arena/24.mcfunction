# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-40 0 ~-120 ~-1 19 ~-81 minecraft:air
fill ~-40 20 ~-120 ~-1 39 ~-81 minecraft:air
fill ~-40 40 ~-120 ~-1 59 ~-81 minecraft:air
fill ~-40 60 ~-120 ~-1 79 ~-81 minecraft:air
fill ~-40 80 ~-120 ~-1 99 ~-81 minecraft:air
fill ~-40 100 ~-120 ~-1 119 ~-81 minecraft:air
fill ~-40 120 ~-120 ~-1 139 ~-81 minecraft:air
fill ~-40 140 ~-120 ~-1 159 ~-81 minecraft:air
fill ~-40 160 ~-120 ~-1 160 ~-81 minecraft:air
execute positioned ~-40 0 ~-120 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-120 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-120 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-120 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-120 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-120 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-120 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-120 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
