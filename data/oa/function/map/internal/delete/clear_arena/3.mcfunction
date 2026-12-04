# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-80 0 ~-200 ~-41 19 ~-161 minecraft:air
fill ~-80 20 ~-200 ~-41 39 ~-161 minecraft:air
fill ~-80 40 ~-200 ~-41 59 ~-161 minecraft:air
fill ~-80 60 ~-200 ~-41 79 ~-161 minecraft:air
fill ~-80 80 ~-200 ~-41 99 ~-161 minecraft:air
fill ~-80 100 ~-200 ~-41 119 ~-161 minecraft:air
fill ~-80 120 ~-200 ~-41 139 ~-161 minecraft:air
fill ~-80 140 ~-200 ~-41 159 ~-161 minecraft:air
fill ~-80 160 ~-200 ~-41 160 ~-161 minecraft:air
execute positioned ~-80 0 ~-200 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-200 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-200 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-200 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-200 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-200 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-200 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-200 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
