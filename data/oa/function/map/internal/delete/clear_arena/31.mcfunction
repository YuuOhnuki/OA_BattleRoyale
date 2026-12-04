# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-162 0 ~-82 ~-123 19 ~-43 minecraft:air
fill ~-162 20 ~-82 ~-123 39 ~-43 minecraft:air
fill ~-162 40 ~-82 ~-123 59 ~-43 minecraft:air
fill ~-162 60 ~-82 ~-123 79 ~-43 minecraft:air
fill ~-162 80 ~-82 ~-123 99 ~-43 minecraft:air
fill ~-162 100 ~-82 ~-123 119 ~-43 minecraft:air
fill ~-162 120 ~-82 ~-123 139 ~-43 minecraft:air
fill ~-162 140 ~-82 ~-123 159 ~-43 minecraft:air
fill ~-162 160 ~-82 ~-123 160 ~-43 minecraft:air
execute positioned ~-162 0 ~-82 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-82 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-82 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-82 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-82 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-82 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-82 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-82 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
