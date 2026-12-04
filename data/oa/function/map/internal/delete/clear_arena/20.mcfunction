# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-200 0 ~-120 ~-161 19 ~-81 minecraft:air
fill ~-200 20 ~-120 ~-161 39 ~-81 minecraft:air
fill ~-200 40 ~-120 ~-161 59 ~-81 minecraft:air
fill ~-200 60 ~-120 ~-161 79 ~-81 minecraft:air
fill ~-200 80 ~-120 ~-161 99 ~-81 minecraft:air
fill ~-200 100 ~-120 ~-161 119 ~-81 minecraft:air
fill ~-200 120 ~-120 ~-161 139 ~-81 minecraft:air
fill ~-200 140 ~-120 ~-161 159 ~-81 minecraft:air
fill ~-200 160 ~-120 ~-161 160 ~-81 minecraft:air
execute positioned ~-200 0 ~-120 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-120 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-120 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-120 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-120 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-120 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-120 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-120 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
