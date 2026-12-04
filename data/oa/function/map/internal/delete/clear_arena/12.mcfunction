# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-122 0 ~-162 ~-83 19 ~-123 minecraft:air
fill ~-122 20 ~-162 ~-83 39 ~-123 minecraft:air
fill ~-122 40 ~-162 ~-83 59 ~-123 minecraft:air
fill ~-122 60 ~-162 ~-83 79 ~-123 minecraft:air
fill ~-122 80 ~-162 ~-83 99 ~-123 minecraft:air
fill ~-122 100 ~-162 ~-83 119 ~-123 minecraft:air
fill ~-122 120 ~-162 ~-83 139 ~-123 minecraft:air
fill ~-122 140 ~-162 ~-83 159 ~-123 minecraft:air
fill ~-122 160 ~-162 ~-83 160 ~-123 minecraft:air
execute positioned ~-122 0 ~-162 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-162 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-162 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-162 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-162 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-162 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-162 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-162 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
