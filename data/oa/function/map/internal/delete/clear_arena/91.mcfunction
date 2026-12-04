# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-162 0 ~158 ~-123 17 ~202 minecraft:air
fill ~-162 18 ~158 ~-123 35 ~202 minecraft:air
fill ~-162 36 ~158 ~-123 53 ~202 minecraft:air
fill ~-162 54 ~158 ~-123 71 ~202 minecraft:air
fill ~-162 72 ~158 ~-123 89 ~202 minecraft:air
fill ~-162 90 ~158 ~-123 107 ~202 minecraft:air
fill ~-162 108 ~158 ~-123 125 ~202 minecraft:air
fill ~-162 126 ~158 ~-123 143 ~202 minecraft:air
fill ~-162 144 ~158 ~-123 160 ~202 minecraft:air
execute positioned ~-162 0 ~158 run kill @e[tag=br.chest,dx=39,dy=160,dz=44]
execute positioned ~-162 0 ~158 run kill @e[tag=br.ore,dx=39,dy=160,dz=44]
execute positioned ~-162 0 ~158 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=44]
execute positioned ~-162 0 ~158 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=44]
execute positioned ~-162 0 ~158 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=44]
execute positioned ~-162 0 ~158 run kill @e[tag=oa.gim,dx=39,dy=160,dz=44]
execute positioned ~-162 0 ~158 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=44]
execute positioned ~-162 0 ~158 run kill @e[tag=oa.isle,dx=39,dy=160,dz=44]
