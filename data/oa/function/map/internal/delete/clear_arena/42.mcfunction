# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-122 0 ~-42 ~-83 19 ~-3 minecraft:air
fill ~-122 20 ~-42 ~-83 39 ~-3 minecraft:air
fill ~-122 40 ~-42 ~-83 59 ~-3 minecraft:air
fill ~-122 60 ~-42 ~-83 79 ~-3 minecraft:air
fill ~-122 80 ~-42 ~-83 99 ~-3 minecraft:air
fill ~-122 100 ~-42 ~-83 119 ~-3 minecraft:air
fill ~-122 120 ~-42 ~-83 139 ~-3 minecraft:air
fill ~-122 140 ~-42 ~-83 159 ~-3 minecraft:air
fill ~-122 160 ~-42 ~-83 160 ~-3 minecraft:air
execute positioned ~-122 0 ~-42 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-42 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-42 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-42 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-42 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-42 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-42 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-42 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
