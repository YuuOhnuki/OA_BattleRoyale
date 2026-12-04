# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-80 0 ~-40 ~-41 19 ~-1 minecraft:air
fill ~-80 20 ~-40 ~-41 39 ~-1 minecraft:air
fill ~-80 40 ~-40 ~-41 59 ~-1 minecraft:air
fill ~-80 60 ~-40 ~-41 79 ~-1 minecraft:air
fill ~-80 80 ~-40 ~-41 99 ~-1 minecraft:air
fill ~-80 100 ~-40 ~-41 119 ~-1 minecraft:air
fill ~-80 120 ~-40 ~-41 139 ~-1 minecraft:air
fill ~-80 140 ~-40 ~-41 159 ~-1 minecraft:air
fill ~-80 160 ~-40 ~-41 160 ~-1 minecraft:air
execute positioned ~-80 0 ~-40 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-40 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-40 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-40 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-40 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-40 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-40 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~-40 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
