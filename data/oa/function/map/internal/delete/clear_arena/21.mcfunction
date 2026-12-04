# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-162 0 ~-122 ~-123 19 ~-83 minecraft:air
fill ~-162 20 ~-122 ~-123 39 ~-83 minecraft:air
fill ~-162 40 ~-122 ~-123 59 ~-83 minecraft:air
fill ~-162 60 ~-122 ~-123 79 ~-83 minecraft:air
fill ~-162 80 ~-122 ~-123 99 ~-83 minecraft:air
fill ~-162 100 ~-122 ~-123 119 ~-83 minecraft:air
fill ~-162 120 ~-122 ~-123 139 ~-83 minecraft:air
fill ~-162 140 ~-122 ~-123 159 ~-83 minecraft:air
fill ~-162 160 ~-122 ~-123 160 ~-83 minecraft:air
execute positioned ~-162 0 ~-122 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-122 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-122 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-122 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-122 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-122 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-122 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-122 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
