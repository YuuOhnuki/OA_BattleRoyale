# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-120 0 ~-200 ~-81 19 ~-161 minecraft:air
fill ~-120 20 ~-200 ~-81 39 ~-161 minecraft:air
fill ~-120 40 ~-200 ~-81 59 ~-161 minecraft:air
fill ~-120 60 ~-200 ~-81 79 ~-161 minecraft:air
fill ~-120 80 ~-200 ~-81 99 ~-161 minecraft:air
fill ~-120 100 ~-200 ~-81 119 ~-161 minecraft:air
fill ~-120 120 ~-200 ~-81 139 ~-161 minecraft:air
fill ~-120 140 ~-200 ~-81 159 ~-161 minecraft:air
fill ~-120 160 ~-200 ~-81 160 ~-161 minecraft:air
execute positioned ~-120 0 ~-200 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-200 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-200 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-200 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-200 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-200 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-200 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-200 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
