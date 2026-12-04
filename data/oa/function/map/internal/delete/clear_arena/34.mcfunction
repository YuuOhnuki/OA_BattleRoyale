# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-40 0 ~-80 ~-1 19 ~-41 minecraft:air
fill ~-40 20 ~-80 ~-1 39 ~-41 minecraft:air
fill ~-40 40 ~-80 ~-1 59 ~-41 minecraft:air
fill ~-40 60 ~-80 ~-1 79 ~-41 minecraft:air
fill ~-40 80 ~-80 ~-1 99 ~-41 minecraft:air
fill ~-40 100 ~-80 ~-1 119 ~-41 minecraft:air
fill ~-40 120 ~-80 ~-1 139 ~-41 minecraft:air
fill ~-40 140 ~-80 ~-1 159 ~-41 minecraft:air
fill ~-40 160 ~-80 ~-1 160 ~-41 minecraft:air
execute positioned ~-40 0 ~-80 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-80 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-80 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-80 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-80 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-80 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-80 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-80 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
