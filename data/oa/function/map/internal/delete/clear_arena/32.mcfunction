# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-122 0 ~-82 ~-83 19 ~-43 minecraft:air
fill ~-122 20 ~-82 ~-83 39 ~-43 minecraft:air
fill ~-122 40 ~-82 ~-83 59 ~-43 minecraft:air
fill ~-122 60 ~-82 ~-83 79 ~-43 minecraft:air
fill ~-122 80 ~-82 ~-83 99 ~-43 minecraft:air
fill ~-122 100 ~-82 ~-83 119 ~-43 minecraft:air
fill ~-122 120 ~-82 ~-83 139 ~-43 minecraft:air
fill ~-122 140 ~-82 ~-83 159 ~-43 minecraft:air
fill ~-122 160 ~-82 ~-83 160 ~-43 minecraft:air
execute positioned ~-122 0 ~-82 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-82 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-82 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-82 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-82 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-82 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-82 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-82 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
