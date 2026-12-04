# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-42 0 ~-162 ~-3 19 ~-123 minecraft:air
fill ~-42 20 ~-162 ~-3 39 ~-123 minecraft:air
fill ~-42 40 ~-162 ~-3 59 ~-123 minecraft:air
fill ~-42 60 ~-162 ~-3 79 ~-123 minecraft:air
fill ~-42 80 ~-162 ~-3 99 ~-123 minecraft:air
fill ~-42 100 ~-162 ~-3 119 ~-123 minecraft:air
fill ~-42 120 ~-162 ~-3 139 ~-123 minecraft:air
fill ~-42 140 ~-162 ~-3 159 ~-123 minecraft:air
fill ~-42 160 ~-162 ~-3 160 ~-123 minecraft:air
execute positioned ~-42 0 ~-162 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-162 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-162 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-162 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-162 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-162 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-162 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-162 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
