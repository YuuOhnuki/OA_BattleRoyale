# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~118 0 ~-82 ~157 19 ~-43 minecraft:air
fill ~118 20 ~-82 ~157 39 ~-43 minecraft:air
fill ~118 40 ~-82 ~157 59 ~-43 minecraft:air
fill ~118 60 ~-82 ~157 79 ~-43 minecraft:air
fill ~118 80 ~-82 ~157 99 ~-43 minecraft:air
fill ~118 100 ~-82 ~157 119 ~-43 minecraft:air
fill ~118 120 ~-82 ~157 139 ~-43 minecraft:air
fill ~118 140 ~-82 ~157 159 ~-43 minecraft:air
fill ~118 160 ~-82 ~157 160 ~-43 minecraft:air
execute positioned ~118 0 ~-82 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-82 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-82 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-82 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-82 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-82 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-82 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-82 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
