# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-40 0 ~-160 ~-1 19 ~-121 minecraft:air
fill ~-40 20 ~-160 ~-1 39 ~-121 minecraft:air
fill ~-40 40 ~-160 ~-1 59 ~-121 minecraft:air
fill ~-40 60 ~-160 ~-1 79 ~-121 minecraft:air
fill ~-40 80 ~-160 ~-1 99 ~-121 minecraft:air
fill ~-40 100 ~-160 ~-1 119 ~-121 minecraft:air
fill ~-40 120 ~-160 ~-1 139 ~-121 minecraft:air
fill ~-40 140 ~-160 ~-1 159 ~-121 minecraft:air
fill ~-40 160 ~-160 ~-1 160 ~-121 minecraft:air
execute positioned ~-40 0 ~-160 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-160 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-160 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-160 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-160 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-160 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-160 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-40 0 ~-160 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
