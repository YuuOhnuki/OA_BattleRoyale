# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~80 0 ~-160 ~119 19 ~-121 minecraft:air
fill ~80 20 ~-160 ~119 39 ~-121 minecraft:air
fill ~80 40 ~-160 ~119 59 ~-121 minecraft:air
fill ~80 60 ~-160 ~119 79 ~-121 minecraft:air
fill ~80 80 ~-160 ~119 99 ~-121 minecraft:air
fill ~80 100 ~-160 ~119 119 ~-121 minecraft:air
fill ~80 120 ~-160 ~119 139 ~-121 minecraft:air
fill ~80 140 ~-160 ~119 159 ~-121 minecraft:air
fill ~80 160 ~-160 ~119 160 ~-121 minecraft:air
execute positioned ~80 0 ~-160 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~80 0 ~-160 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~80 0 ~-160 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~80 0 ~-160 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~80 0 ~-160 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~80 0 ~-160 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~80 0 ~-160 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~80 0 ~-160 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
