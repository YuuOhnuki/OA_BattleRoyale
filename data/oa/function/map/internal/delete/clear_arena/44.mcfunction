# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-40 0 ~-40 ~-1 19 ~-1 minecraft:air
fill ~-40 20 ~-40 ~-1 39 ~-1 minecraft:air
fill ~-40 40 ~-40 ~-1 59 ~-1 minecraft:air
fill ~-40 60 ~-40 ~-1 79 ~-1 minecraft:air
fill ~-40 80 ~-40 ~-1 99 ~-1 minecraft:air
fill ~-40 100 ~-40 ~-1 119 ~-1 minecraft:air
fill ~-40 120 ~-40 ~-1 139 ~-1 minecraft:air
fill ~-40 140 ~-40 ~-1 159 ~-1 minecraft:air
fill ~-40 160 ~-40 ~-1 160 ~-1 minecraft:air
execute positioned ~-40 0 ~-40 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-40 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-40 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-40 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-40 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-40 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-40 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-40 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
