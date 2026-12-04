# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-2 0 ~-42 ~37 19 ~-3 minecraft:air
fill ~-2 20 ~-42 ~37 39 ~-3 minecraft:air
fill ~-2 40 ~-42 ~37 59 ~-3 minecraft:air
fill ~-2 60 ~-42 ~37 79 ~-3 minecraft:air
fill ~-2 80 ~-42 ~37 99 ~-3 minecraft:air
fill ~-2 100 ~-42 ~37 119 ~-3 minecraft:air
fill ~-2 120 ~-42 ~37 139 ~-3 minecraft:air
fill ~-2 140 ~-42 ~37 159 ~-3 minecraft:air
fill ~-2 160 ~-42 ~37 160 ~-3 minecraft:air
execute positioned ~-2 0 ~-42 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-42 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-42 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-42 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-42 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-42 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-42 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-42 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
