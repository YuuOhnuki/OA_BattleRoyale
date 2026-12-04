# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-162 0 ~-202 ~-123 19 ~-163 minecraft:air
fill ~-162 20 ~-202 ~-123 39 ~-163 minecraft:air
fill ~-162 40 ~-202 ~-123 59 ~-163 minecraft:air
fill ~-162 60 ~-202 ~-123 79 ~-163 minecraft:air
fill ~-162 80 ~-202 ~-123 99 ~-163 minecraft:air
fill ~-162 100 ~-202 ~-123 119 ~-163 minecraft:air
fill ~-162 120 ~-202 ~-123 139 ~-163 minecraft:air
fill ~-162 140 ~-202 ~-123 159 ~-163 minecraft:air
fill ~-162 160 ~-202 ~-123 160 ~-163 minecraft:air
execute positioned ~-162 0 ~-202 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-202 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-202 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-202 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-202 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-202 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-202 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~-202 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
