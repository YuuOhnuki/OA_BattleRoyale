# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-200 0 ~-160 ~-161 19 ~-121 minecraft:air
fill ~-200 20 ~-160 ~-161 39 ~-121 minecraft:air
fill ~-200 40 ~-160 ~-161 59 ~-121 minecraft:air
fill ~-200 60 ~-160 ~-161 79 ~-121 minecraft:air
fill ~-200 80 ~-160 ~-161 99 ~-121 minecraft:air
fill ~-200 100 ~-160 ~-161 119 ~-121 minecraft:air
fill ~-200 120 ~-160 ~-161 139 ~-121 minecraft:air
fill ~-200 140 ~-160 ~-161 159 ~-121 minecraft:air
fill ~-200 160 ~-160 ~-161 160 ~-121 minecraft:air
execute positioned ~-200 0 ~-160 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-160 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-160 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-160 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-160 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-160 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-160 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~-160 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
