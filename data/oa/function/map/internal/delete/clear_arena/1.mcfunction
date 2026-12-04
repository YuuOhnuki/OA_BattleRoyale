# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-160 0 ~-200 ~-121 19 ~-161 minecraft:air
fill ~-160 20 ~-200 ~-121 39 ~-161 minecraft:air
fill ~-160 40 ~-200 ~-121 59 ~-161 minecraft:air
fill ~-160 60 ~-200 ~-121 79 ~-161 minecraft:air
fill ~-160 80 ~-200 ~-121 99 ~-161 minecraft:air
fill ~-160 100 ~-200 ~-121 119 ~-161 minecraft:air
fill ~-160 120 ~-200 ~-121 139 ~-161 minecraft:air
fill ~-160 140 ~-200 ~-121 159 ~-161 minecraft:air
fill ~-160 160 ~-200 ~-121 160 ~-161 minecraft:air
execute positioned ~-160 0 ~-200 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-200 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-200 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-200 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-200 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-200 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-200 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-200 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
