# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-200 0 ~-40 ~-161 19 ~-1 minecraft:air
fill ~-200 20 ~-40 ~-161 39 ~-1 minecraft:air
fill ~-200 40 ~-40 ~-161 59 ~-1 minecraft:air
fill ~-200 60 ~-40 ~-161 79 ~-1 minecraft:air
fill ~-200 80 ~-40 ~-161 99 ~-1 minecraft:air
fill ~-200 100 ~-40 ~-161 119 ~-1 minecraft:air
fill ~-200 120 ~-40 ~-161 139 ~-1 minecraft:air
fill ~-200 140 ~-40 ~-161 159 ~-1 minecraft:air
fill ~-200 160 ~-40 ~-161 160 ~-1 minecraft:air
execute positioned ~-200 0 ~-40 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-40 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-40 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-40 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-40 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-40 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-40 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-40 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
