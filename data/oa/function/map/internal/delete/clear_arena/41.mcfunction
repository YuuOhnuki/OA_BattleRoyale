# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-160 0 ~-40 ~-121 19 ~-1 minecraft:air
fill ~-160 20 ~-40 ~-121 39 ~-1 minecraft:air
fill ~-160 40 ~-40 ~-121 59 ~-1 minecraft:air
fill ~-160 60 ~-40 ~-121 79 ~-1 minecraft:air
fill ~-160 80 ~-40 ~-121 99 ~-1 minecraft:air
fill ~-160 100 ~-40 ~-121 119 ~-1 minecraft:air
fill ~-160 120 ~-40 ~-121 139 ~-1 minecraft:air
fill ~-160 140 ~-40 ~-121 159 ~-1 minecraft:air
fill ~-160 160 ~-40 ~-121 160 ~-1 minecraft:air
execute positioned ~-160 0 ~-40 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-40 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-40 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-40 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-40 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-40 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-40 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-40 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
