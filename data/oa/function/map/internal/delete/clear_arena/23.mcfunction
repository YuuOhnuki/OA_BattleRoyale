# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-82 0 ~-122 ~-43 19 ~-83 minecraft:air
fill ~-82 20 ~-122 ~-43 39 ~-83 minecraft:air
fill ~-82 40 ~-122 ~-43 59 ~-83 minecraft:air
fill ~-82 60 ~-122 ~-43 79 ~-83 minecraft:air
fill ~-82 80 ~-122 ~-43 99 ~-83 minecraft:air
fill ~-82 100 ~-122 ~-43 119 ~-83 minecraft:air
fill ~-82 120 ~-122 ~-43 139 ~-83 minecraft:air
fill ~-82 140 ~-122 ~-43 159 ~-83 minecraft:air
fill ~-82 160 ~-122 ~-43 160 ~-83 minecraft:air
execute positioned ~-82 0 ~-122 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-122 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-122 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-122 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-122 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-122 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-122 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-122 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
