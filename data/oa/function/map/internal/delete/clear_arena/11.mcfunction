# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-160 0 ~-160 ~-121 19 ~-121 minecraft:air
fill ~-160 20 ~-160 ~-121 39 ~-121 minecraft:air
fill ~-160 40 ~-160 ~-121 59 ~-121 minecraft:air
fill ~-160 60 ~-160 ~-121 79 ~-121 minecraft:air
fill ~-160 80 ~-160 ~-121 99 ~-121 minecraft:air
fill ~-160 100 ~-160 ~-121 119 ~-121 minecraft:air
fill ~-160 120 ~-160 ~-121 139 ~-121 minecraft:air
fill ~-160 140 ~-160 ~-121 159 ~-121 minecraft:air
fill ~-160 160 ~-160 ~-121 160 ~-121 minecraft:air
execute positioned ~-160 0 ~-160 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-160 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-160 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-160 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-160 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-160 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-160 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-160 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
