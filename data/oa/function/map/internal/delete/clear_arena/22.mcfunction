# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-122 0 ~-122 ~-83 19 ~-83 minecraft:air
fill ~-122 20 ~-122 ~-83 39 ~-83 minecraft:air
fill ~-122 40 ~-122 ~-83 59 ~-83 minecraft:air
fill ~-122 60 ~-122 ~-83 79 ~-83 minecraft:air
fill ~-122 80 ~-122 ~-83 99 ~-83 minecraft:air
fill ~-122 100 ~-122 ~-83 119 ~-83 minecraft:air
fill ~-122 120 ~-122 ~-83 139 ~-83 minecraft:air
fill ~-122 140 ~-122 ~-83 159 ~-83 minecraft:air
fill ~-122 160 ~-122 ~-83 160 ~-83 minecraft:air
execute positioned ~-122 0 ~-122 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-122 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-122 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-122 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-122 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-122 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-122 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-122 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
