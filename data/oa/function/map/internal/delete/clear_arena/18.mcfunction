# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~118 0 ~-162 ~157 19 ~-123 minecraft:air
fill ~118 20 ~-162 ~157 39 ~-123 minecraft:air
fill ~118 40 ~-162 ~157 59 ~-123 minecraft:air
fill ~118 60 ~-162 ~157 79 ~-123 minecraft:air
fill ~118 80 ~-162 ~157 99 ~-123 minecraft:air
fill ~118 100 ~-162 ~157 119 ~-123 minecraft:air
fill ~118 120 ~-162 ~157 139 ~-123 minecraft:air
fill ~118 140 ~-162 ~157 159 ~-123 minecraft:air
fill ~118 160 ~-162 ~157 160 ~-123 minecraft:air
execute positioned ~118 0 ~-162 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-162 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-162 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-162 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-162 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-162 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-162 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-162 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
