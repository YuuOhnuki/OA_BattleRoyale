# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-2 0 ~-162 ~37 19 ~-123 minecraft:air
fill ~-2 20 ~-162 ~37 39 ~-123 minecraft:air
fill ~-2 40 ~-162 ~37 59 ~-123 minecraft:air
fill ~-2 60 ~-162 ~37 79 ~-123 minecraft:air
fill ~-2 80 ~-162 ~37 99 ~-123 minecraft:air
fill ~-2 100 ~-162 ~37 119 ~-123 minecraft:air
fill ~-2 120 ~-162 ~37 139 ~-123 minecraft:air
fill ~-2 140 ~-162 ~37 159 ~-123 minecraft:air
fill ~-2 160 ~-162 ~37 160 ~-123 minecraft:air
execute positioned ~-2 0 ~-162 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-162 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-162 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-162 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-162 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-162 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-162 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-162 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
