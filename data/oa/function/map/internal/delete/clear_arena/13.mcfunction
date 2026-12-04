# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-82 0 ~-162 ~-43 19 ~-123 minecraft:air
fill ~-82 20 ~-162 ~-43 39 ~-123 minecraft:air
fill ~-82 40 ~-162 ~-43 59 ~-123 minecraft:air
fill ~-82 60 ~-162 ~-43 79 ~-123 minecraft:air
fill ~-82 80 ~-162 ~-43 99 ~-123 minecraft:air
fill ~-82 100 ~-162 ~-43 119 ~-123 minecraft:air
fill ~-82 120 ~-162 ~-43 139 ~-123 minecraft:air
fill ~-82 140 ~-162 ~-43 159 ~-123 minecraft:air
fill ~-82 160 ~-162 ~-43 160 ~-123 minecraft:air
execute positioned ~-82 0 ~-162 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-162 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-162 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-162 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-162 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-162 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-162 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-162 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
