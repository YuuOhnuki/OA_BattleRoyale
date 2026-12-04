# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-42 0 ~-2 ~-3 19 ~37 minecraft:air
fill ~-42 20 ~-2 ~-3 39 ~37 minecraft:air
fill ~-42 40 ~-2 ~-3 59 ~37 minecraft:air
fill ~-42 60 ~-2 ~-3 79 ~37 minecraft:air
fill ~-42 80 ~-2 ~-3 99 ~37 minecraft:air
fill ~-42 100 ~-2 ~-3 119 ~37 minecraft:air
fill ~-42 120 ~-2 ~-3 139 ~37 minecraft:air
fill ~-42 140 ~-2 ~-3 159 ~37 minecraft:air
fill ~-42 160 ~-2 ~-3 160 ~37 minecraft:air
execute positioned ~-42 0 ~-2 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-2 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-2 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-2 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-2 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-2 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-2 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-2 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
