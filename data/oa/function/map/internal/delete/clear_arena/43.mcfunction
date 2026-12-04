# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-82 0 ~-42 ~-43 19 ~-3 minecraft:air
fill ~-82 20 ~-42 ~-43 39 ~-3 minecraft:air
fill ~-82 40 ~-42 ~-43 59 ~-3 minecraft:air
fill ~-82 60 ~-42 ~-43 79 ~-3 minecraft:air
fill ~-82 80 ~-42 ~-43 99 ~-3 minecraft:air
fill ~-82 100 ~-42 ~-43 119 ~-3 minecraft:air
fill ~-82 120 ~-42 ~-43 139 ~-3 minecraft:air
fill ~-82 140 ~-42 ~-43 159 ~-3 minecraft:air
fill ~-82 160 ~-42 ~-43 160 ~-3 minecraft:air
execute positioned ~-82 0 ~-42 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-42 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-42 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-42 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-42 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-42 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-42 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-42 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
