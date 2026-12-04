# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-2 0 ~118 ~37 19 ~157 minecraft:air
fill ~-2 20 ~118 ~37 39 ~157 minecraft:air
fill ~-2 40 ~118 ~37 59 ~157 minecraft:air
fill ~-2 60 ~118 ~37 79 ~157 minecraft:air
fill ~-2 80 ~118 ~37 99 ~157 minecraft:air
fill ~-2 100 ~118 ~37 119 ~157 minecraft:air
fill ~-2 120 ~118 ~37 139 ~157 minecraft:air
fill ~-2 140 ~118 ~37 159 ~157 minecraft:air
fill ~-2 160 ~118 ~37 160 ~157 minecraft:air
execute positioned ~-2 0 ~118 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~118 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~118 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~118 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~118 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~118 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~118 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~118 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
