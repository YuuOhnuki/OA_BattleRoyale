# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-202 0 ~-162 ~-163 19 ~-123 minecraft:air
fill ~-202 20 ~-162 ~-163 39 ~-123 minecraft:air
fill ~-202 40 ~-162 ~-163 59 ~-123 minecraft:air
fill ~-202 60 ~-162 ~-163 79 ~-123 minecraft:air
fill ~-202 80 ~-162 ~-163 99 ~-123 minecraft:air
fill ~-202 100 ~-162 ~-163 119 ~-123 minecraft:air
fill ~-202 120 ~-162 ~-163 139 ~-123 minecraft:air
fill ~-202 140 ~-162 ~-163 159 ~-123 minecraft:air
fill ~-202 160 ~-162 ~-163 160 ~-123 minecraft:air
execute positioned ~-202 0 ~-162 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-162 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-162 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-162 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-162 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-162 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-162 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-162 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
