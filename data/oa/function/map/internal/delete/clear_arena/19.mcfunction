# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~158 0 ~-162 ~202 17 ~-123 minecraft:air
fill ~158 18 ~-162 ~202 35 ~-123 minecraft:air
fill ~158 36 ~-162 ~202 53 ~-123 minecraft:air
fill ~158 54 ~-162 ~202 71 ~-123 minecraft:air
fill ~158 72 ~-162 ~202 89 ~-123 minecraft:air
fill ~158 90 ~-162 ~202 107 ~-123 minecraft:air
fill ~158 108 ~-162 ~202 125 ~-123 minecraft:air
fill ~158 126 ~-162 ~202 143 ~-123 minecraft:air
fill ~158 144 ~-162 ~202 160 ~-123 minecraft:air
execute positioned ~158 0 ~-162 run kill @e[tag=br.chest,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-162 run kill @e[tag=br.ore,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-162 run kill @e[tag=br.matchloot,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-162 run kill @e[tag=br.supply_wait,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-162 run kill @e[tag=br.supply_crate,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-162 run kill @e[tag=oa.gim,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-162 run kill @e[tag=oa.mdeco,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-162 run kill @e[tag=oa.isle,dx=44,dy=160,dz=39]
