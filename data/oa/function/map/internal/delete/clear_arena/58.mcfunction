# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~118 0 ~-2 ~157 19 ~37 minecraft:air
fill ~118 20 ~-2 ~157 39 ~37 minecraft:air
fill ~118 40 ~-2 ~157 59 ~37 minecraft:air
fill ~118 60 ~-2 ~157 79 ~37 minecraft:air
fill ~118 80 ~-2 ~157 99 ~37 minecraft:air
fill ~118 100 ~-2 ~157 119 ~37 minecraft:air
fill ~118 120 ~-2 ~157 139 ~37 minecraft:air
fill ~118 140 ~-2 ~157 159 ~37 minecraft:air
fill ~118 160 ~-2 ~157 160 ~37 minecraft:air
execute positioned ~118 0 ~-2 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-2 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-2 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-2 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-2 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-2 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-2 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-2 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
