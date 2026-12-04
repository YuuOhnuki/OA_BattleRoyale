# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-82 0 ~-82 ~-43 19 ~-43 minecraft:air
fill ~-82 20 ~-82 ~-43 39 ~-43 minecraft:air
fill ~-82 40 ~-82 ~-43 59 ~-43 minecraft:air
fill ~-82 60 ~-82 ~-43 79 ~-43 minecraft:air
fill ~-82 80 ~-82 ~-43 99 ~-43 minecraft:air
fill ~-82 100 ~-82 ~-43 119 ~-43 minecraft:air
fill ~-82 120 ~-82 ~-43 139 ~-43 minecraft:air
fill ~-82 140 ~-82 ~-43 159 ~-43 minecraft:air
fill ~-82 160 ~-82 ~-43 160 ~-43 minecraft:air
execute positioned ~-82 0 ~-82 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-82 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-82 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-82 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-82 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-82 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-82 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-82 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
