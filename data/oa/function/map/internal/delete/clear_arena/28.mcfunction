# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~118 0 ~-122 ~157 19 ~-83 minecraft:air
fill ~118 20 ~-122 ~157 39 ~-83 minecraft:air
fill ~118 40 ~-122 ~157 59 ~-83 minecraft:air
fill ~118 60 ~-122 ~157 79 ~-83 minecraft:air
fill ~118 80 ~-122 ~157 99 ~-83 minecraft:air
fill ~118 100 ~-122 ~157 119 ~-83 minecraft:air
fill ~118 120 ~-122 ~157 139 ~-83 minecraft:air
fill ~118 140 ~-122 ~157 159 ~-83 minecraft:air
fill ~118 160 ~-122 ~157 160 ~-83 minecraft:air
execute positioned ~118 0 ~-122 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-122 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-122 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-122 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-122 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-122 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-122 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-122 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
