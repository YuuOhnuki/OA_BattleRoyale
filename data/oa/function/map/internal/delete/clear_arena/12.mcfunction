# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-120 0 ~-160 ~-81 19 ~-121 minecraft:air
fill ~-120 20 ~-160 ~-81 39 ~-121 minecraft:air
fill ~-120 40 ~-160 ~-81 59 ~-121 minecraft:air
fill ~-120 60 ~-160 ~-81 79 ~-121 minecraft:air
fill ~-120 80 ~-160 ~-81 99 ~-121 minecraft:air
fill ~-120 100 ~-160 ~-81 119 ~-121 minecraft:air
fill ~-120 120 ~-160 ~-81 139 ~-121 minecraft:air
fill ~-120 140 ~-160 ~-81 159 ~-121 minecraft:air
fill ~-120 160 ~-160 ~-81 160 ~-121 minecraft:air
execute positioned ~-120 0 ~-160 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-160 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-160 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-160 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-160 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-160 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-160 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~-160 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
