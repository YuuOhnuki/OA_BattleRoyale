# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-200 0 ~-200 ~-161 19 ~-161 minecraft:air
fill ~-200 20 ~-200 ~-161 39 ~-161 minecraft:air
fill ~-200 40 ~-200 ~-161 59 ~-161 minecraft:air
fill ~-200 60 ~-200 ~-161 79 ~-161 minecraft:air
fill ~-200 80 ~-200 ~-161 99 ~-161 minecraft:air
fill ~-200 100 ~-200 ~-161 119 ~-161 minecraft:air
fill ~-200 120 ~-200 ~-161 139 ~-161 minecraft:air
fill ~-200 140 ~-200 ~-161 159 ~-161 minecraft:air
fill ~-200 160 ~-200 ~-161 160 ~-161 minecraft:air
execute positioned ~-200 0 ~-200 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-200 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-200 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-200 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-200 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-200 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-200 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-200 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
