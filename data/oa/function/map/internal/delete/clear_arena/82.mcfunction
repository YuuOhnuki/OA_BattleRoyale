# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-122 0 ~118 ~-83 19 ~157 minecraft:air
fill ~-122 20 ~118 ~-83 39 ~157 minecraft:air
fill ~-122 40 ~118 ~-83 59 ~157 minecraft:air
fill ~-122 60 ~118 ~-83 79 ~157 minecraft:air
fill ~-122 80 ~118 ~-83 99 ~157 minecraft:air
fill ~-122 100 ~118 ~-83 119 ~157 minecraft:air
fill ~-122 120 ~118 ~-83 139 ~157 minecraft:air
fill ~-122 140 ~118 ~-83 159 ~157 minecraft:air
fill ~-122 160 ~118 ~-83 160 ~157 minecraft:air
execute positioned ~-122 0 ~118 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~118 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~118 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~118 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~118 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~118 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~118 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~118 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
