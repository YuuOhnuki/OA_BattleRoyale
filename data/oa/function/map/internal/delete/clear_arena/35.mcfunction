# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-2 0 ~-82 ~37 19 ~-43 minecraft:air
fill ~-2 20 ~-82 ~37 39 ~-43 minecraft:air
fill ~-2 40 ~-82 ~37 59 ~-43 minecraft:air
fill ~-2 60 ~-82 ~37 79 ~-43 minecraft:air
fill ~-2 80 ~-82 ~37 99 ~-43 minecraft:air
fill ~-2 100 ~-82 ~37 119 ~-43 minecraft:air
fill ~-2 120 ~-82 ~37 139 ~-43 minecraft:air
fill ~-2 140 ~-82 ~37 159 ~-43 minecraft:air
fill ~-2 160 ~-82 ~37 160 ~-43 minecraft:air
execute positioned ~-2 0 ~-82 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-82 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-82 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-82 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-82 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-82 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-82 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-82 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
