# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-42 0 ~158 ~-3 17 ~202 minecraft:air
fill ~-42 18 ~158 ~-3 35 ~202 minecraft:air
fill ~-42 36 ~158 ~-3 53 ~202 minecraft:air
fill ~-42 54 ~158 ~-3 71 ~202 minecraft:air
fill ~-42 72 ~158 ~-3 89 ~202 minecraft:air
fill ~-42 90 ~158 ~-3 107 ~202 minecraft:air
fill ~-42 108 ~158 ~-3 125 ~202 minecraft:air
fill ~-42 126 ~158 ~-3 143 ~202 minecraft:air
fill ~-42 144 ~158 ~-3 160 ~202 minecraft:air
execute positioned ~-42 0 ~158 run kill @e[tag=br.chest,dx=39,dy=160,dz=44]
execute positioned ~-42 0 ~158 run kill @e[tag=br.ore,dx=39,dy=160,dz=44]
execute positioned ~-42 0 ~158 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=44]
execute positioned ~-42 0 ~158 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=44]
execute positioned ~-42 0 ~158 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=44]
execute positioned ~-42 0 ~158 run kill @e[tag=oa.gim,dx=39,dy=160,dz=44]
execute positioned ~-42 0 ~158 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=44]
execute positioned ~-42 0 ~158 run kill @e[tag=oa.isle,dx=39,dy=160,dz=44]
