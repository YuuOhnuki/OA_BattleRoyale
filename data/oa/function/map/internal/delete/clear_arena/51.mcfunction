# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-162 0 ~-2 ~-123 19 ~37 minecraft:air
fill ~-162 20 ~-2 ~-123 39 ~37 minecraft:air
fill ~-162 40 ~-2 ~-123 59 ~37 minecraft:air
fill ~-162 60 ~-2 ~-123 79 ~37 minecraft:air
fill ~-162 80 ~-2 ~-123 99 ~37 minecraft:air
fill ~-162 100 ~-2 ~-123 119 ~37 minecraft:air
fill ~-162 120 ~-2 ~-123 139 ~37 minecraft:air
fill ~-162 140 ~-2 ~-123 159 ~37 minecraft:air
fill ~-162 160 ~-2 ~-123 160 ~37 minecraft:air
execute positioned ~-162 0 ~-2 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-2 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-2 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-2 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-2 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-2 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-2 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-2 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
