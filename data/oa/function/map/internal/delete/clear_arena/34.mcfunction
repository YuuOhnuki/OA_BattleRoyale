# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-42 0 ~-82 ~-3 19 ~-43 minecraft:air
fill ~-42 20 ~-82 ~-3 39 ~-43 minecraft:air
fill ~-42 40 ~-82 ~-3 59 ~-43 minecraft:air
fill ~-42 60 ~-82 ~-3 79 ~-43 minecraft:air
fill ~-42 80 ~-82 ~-3 99 ~-43 minecraft:air
fill ~-42 100 ~-82 ~-3 119 ~-43 minecraft:air
fill ~-42 120 ~-82 ~-3 139 ~-43 minecraft:air
fill ~-42 140 ~-82 ~-3 159 ~-43 minecraft:air
fill ~-42 160 ~-82 ~-3 160 ~-43 minecraft:air
execute positioned ~-42 0 ~-82 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-82 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-82 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-82 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-82 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-82 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-82 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-82 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
