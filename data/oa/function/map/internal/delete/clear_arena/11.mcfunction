# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-162 0 ~-162 ~-123 19 ~-123 minecraft:air
fill ~-162 20 ~-162 ~-123 39 ~-123 minecraft:air
fill ~-162 40 ~-162 ~-123 59 ~-123 minecraft:air
fill ~-162 60 ~-162 ~-123 79 ~-123 minecraft:air
fill ~-162 80 ~-162 ~-123 99 ~-123 minecraft:air
fill ~-162 100 ~-162 ~-123 119 ~-123 minecraft:air
fill ~-162 120 ~-162 ~-123 139 ~-123 minecraft:air
fill ~-162 140 ~-162 ~-123 159 ~-123 minecraft:air
fill ~-162 160 ~-162 ~-123 160 ~-123 minecraft:air
execute positioned ~-162 0 ~-162 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-162 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-162 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-162 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-162 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-162 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-162 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-162 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
