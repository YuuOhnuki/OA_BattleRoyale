# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-200 0 ~-80 ~-161 19 ~-41 minecraft:air
fill ~-200 20 ~-80 ~-161 39 ~-41 minecraft:air
fill ~-200 40 ~-80 ~-161 59 ~-41 minecraft:air
fill ~-200 60 ~-80 ~-161 79 ~-41 minecraft:air
fill ~-200 80 ~-80 ~-161 99 ~-41 minecraft:air
fill ~-200 100 ~-80 ~-161 119 ~-41 minecraft:air
fill ~-200 120 ~-80 ~-161 139 ~-41 minecraft:air
fill ~-200 140 ~-80 ~-161 159 ~-41 minecraft:air
fill ~-200 160 ~-80 ~-161 160 ~-41 minecraft:air
execute positioned ~-200 0 ~-80 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-80 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-80 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-80 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-80 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-80 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-80 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-80 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
