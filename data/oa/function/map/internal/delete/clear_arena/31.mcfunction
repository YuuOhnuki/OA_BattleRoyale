# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-160 0 ~-80 ~-121 19 ~-41 minecraft:air
fill ~-160 20 ~-80 ~-121 39 ~-41 minecraft:air
fill ~-160 40 ~-80 ~-121 59 ~-41 minecraft:air
fill ~-160 60 ~-80 ~-121 79 ~-41 minecraft:air
fill ~-160 80 ~-80 ~-121 99 ~-41 minecraft:air
fill ~-160 100 ~-80 ~-121 119 ~-41 minecraft:air
fill ~-160 120 ~-80 ~-121 139 ~-41 minecraft:air
fill ~-160 140 ~-80 ~-121 159 ~-41 minecraft:air
fill ~-160 160 ~-80 ~-121 160 ~-41 minecraft:air
execute positioned ~-160 0 ~-80 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-80 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-80 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-80 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-80 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-80 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-80 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~-80 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
