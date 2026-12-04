# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-42 0 ~-122 ~-3 19 ~-83 minecraft:air
fill ~-42 20 ~-122 ~-3 39 ~-83 minecraft:air
fill ~-42 40 ~-122 ~-3 59 ~-83 minecraft:air
fill ~-42 60 ~-122 ~-3 79 ~-83 minecraft:air
fill ~-42 80 ~-122 ~-3 99 ~-83 minecraft:air
fill ~-42 100 ~-122 ~-3 119 ~-83 minecraft:air
fill ~-42 120 ~-122 ~-3 139 ~-83 minecraft:air
fill ~-42 140 ~-122 ~-3 159 ~-83 minecraft:air
fill ~-42 160 ~-122 ~-3 160 ~-83 minecraft:air
execute positioned ~-42 0 ~-122 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-122 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-122 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-122 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-122 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-122 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-122 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-122 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
