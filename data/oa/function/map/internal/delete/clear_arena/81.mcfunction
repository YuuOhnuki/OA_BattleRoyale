# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-162 0 ~118 ~-123 19 ~157 minecraft:air
fill ~-162 20 ~118 ~-123 39 ~157 minecraft:air
fill ~-162 40 ~118 ~-123 59 ~157 minecraft:air
fill ~-162 60 ~118 ~-123 79 ~157 minecraft:air
fill ~-162 80 ~118 ~-123 99 ~157 minecraft:air
fill ~-162 100 ~118 ~-123 119 ~157 minecraft:air
fill ~-162 120 ~118 ~-123 139 ~157 minecraft:air
fill ~-162 140 ~118 ~-123 159 ~157 minecraft:air
fill ~-162 160 ~118 ~-123 160 ~157 minecraft:air
execute positioned ~-162 0 ~118 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~118 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~118 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~118 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~118 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~118 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~118 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~118 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
