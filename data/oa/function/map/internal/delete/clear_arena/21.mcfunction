# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-160 0 ~-120 ~-121 19 ~-81 minecraft:air
fill ~-160 20 ~-120 ~-121 39 ~-81 minecraft:air
fill ~-160 40 ~-120 ~-121 59 ~-81 minecraft:air
fill ~-160 60 ~-120 ~-121 79 ~-81 minecraft:air
fill ~-160 80 ~-120 ~-121 99 ~-81 minecraft:air
fill ~-160 100 ~-120 ~-121 119 ~-81 minecraft:air
fill ~-160 120 ~-120 ~-121 139 ~-81 minecraft:air
fill ~-160 140 ~-120 ~-121 159 ~-81 minecraft:air
fill ~-160 160 ~-120 ~-121 160 ~-81 minecraft:air
execute positioned ~-160 0 ~-120 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-120 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-120 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-120 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-120 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-120 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-120 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-120 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
