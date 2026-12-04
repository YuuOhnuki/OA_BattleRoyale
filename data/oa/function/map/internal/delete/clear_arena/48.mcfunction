# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~118 0 ~-42 ~157 19 ~-3 minecraft:air
fill ~118 20 ~-42 ~157 39 ~-3 minecraft:air
fill ~118 40 ~-42 ~157 59 ~-3 minecraft:air
fill ~118 60 ~-42 ~157 79 ~-3 minecraft:air
fill ~118 80 ~-42 ~157 99 ~-3 minecraft:air
fill ~118 100 ~-42 ~157 119 ~-3 minecraft:air
fill ~118 120 ~-42 ~157 139 ~-3 minecraft:air
fill ~118 140 ~-42 ~157 159 ~-3 minecraft:air
fill ~118 160 ~-42 ~157 160 ~-3 minecraft:air
execute positioned ~118 0 ~-42 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-42 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-42 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-42 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-42 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-42 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-42 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-42 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
