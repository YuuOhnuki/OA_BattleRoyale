# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~40 0 ~-200 ~79 19 ~-161 minecraft:air
fill ~40 20 ~-200 ~79 39 ~-161 minecraft:air
fill ~40 40 ~-200 ~79 59 ~-161 minecraft:air
fill ~40 60 ~-200 ~79 79 ~-161 minecraft:air
fill ~40 80 ~-200 ~79 99 ~-161 minecraft:air
fill ~40 100 ~-200 ~79 119 ~-161 minecraft:air
fill ~40 120 ~-200 ~79 139 ~-161 minecraft:air
fill ~40 140 ~-200 ~79 159 ~-161 minecraft:air
fill ~40 160 ~-200 ~79 160 ~-161 minecraft:air
execute positioned ~40 0 ~-200 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~40 0 ~-200 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~40 0 ~-200 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~40 0 ~-200 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~40 0 ~-200 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~40 0 ~-200 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~40 0 ~-200 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~40 0 ~-200 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
