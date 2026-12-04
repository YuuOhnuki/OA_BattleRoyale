# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-82 0 ~118 ~-43 19 ~157 minecraft:air
fill ~-82 20 ~118 ~-43 39 ~157 minecraft:air
fill ~-82 40 ~118 ~-43 59 ~157 minecraft:air
fill ~-82 60 ~118 ~-43 79 ~157 minecraft:air
fill ~-82 80 ~118 ~-43 99 ~157 minecraft:air
fill ~-82 100 ~118 ~-43 119 ~157 minecraft:air
fill ~-82 120 ~118 ~-43 139 ~157 minecraft:air
fill ~-82 140 ~118 ~-43 159 ~157 minecraft:air
fill ~-82 160 ~118 ~-43 160 ~157 minecraft:air
execute positioned ~-82 0 ~118 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~118 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~118 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~118 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~118 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~118 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~118 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~118 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
