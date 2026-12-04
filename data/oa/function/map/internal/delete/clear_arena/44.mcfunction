# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-42 0 ~-42 ~-3 19 ~-3 minecraft:air
fill ~-42 20 ~-42 ~-3 39 ~-3 minecraft:air
fill ~-42 40 ~-42 ~-3 59 ~-3 minecraft:air
fill ~-42 60 ~-42 ~-3 79 ~-3 minecraft:air
fill ~-42 80 ~-42 ~-3 99 ~-3 minecraft:air
fill ~-42 100 ~-42 ~-3 119 ~-3 minecraft:air
fill ~-42 120 ~-42 ~-3 139 ~-3 minecraft:air
fill ~-42 140 ~-42 ~-3 159 ~-3 minecraft:air
fill ~-42 160 ~-42 ~-3 160 ~-3 minecraft:air
execute positioned ~-42 0 ~-42 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-42 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-42 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-42 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-42 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-42 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-42 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-42 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
