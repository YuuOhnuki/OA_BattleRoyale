# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-82 0 ~-2 ~-43 19 ~37 minecraft:air
fill ~-82 20 ~-2 ~-43 39 ~37 minecraft:air
fill ~-82 40 ~-2 ~-43 59 ~37 minecraft:air
fill ~-82 60 ~-2 ~-43 79 ~37 minecraft:air
fill ~-82 80 ~-2 ~-43 99 ~37 minecraft:air
fill ~-82 100 ~-2 ~-43 119 ~37 minecraft:air
fill ~-82 120 ~-2 ~-43 139 ~37 minecraft:air
fill ~-82 140 ~-2 ~-43 159 ~37 minecraft:air
fill ~-82 160 ~-2 ~-43 160 ~37 minecraft:air
execute positioned ~-82 0 ~-2 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-2 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-2 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-2 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-2 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-2 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-2 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-2 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
