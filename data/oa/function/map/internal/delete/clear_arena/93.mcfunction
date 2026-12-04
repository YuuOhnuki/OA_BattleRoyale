# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-82 0 ~158 ~-43 17 ~202 minecraft:air
fill ~-82 18 ~158 ~-43 35 ~202 minecraft:air
fill ~-82 36 ~158 ~-43 53 ~202 minecraft:air
fill ~-82 54 ~158 ~-43 71 ~202 minecraft:air
fill ~-82 72 ~158 ~-43 89 ~202 minecraft:air
fill ~-82 90 ~158 ~-43 107 ~202 minecraft:air
fill ~-82 108 ~158 ~-43 125 ~202 minecraft:air
fill ~-82 126 ~158 ~-43 143 ~202 minecraft:air
fill ~-82 144 ~158 ~-43 160 ~202 minecraft:air
execute positioned ~-82 0 ~158 run kill @e[tag=br.chest,dx=39,dy=160,dz=44]
execute positioned ~-82 0 ~158 run kill @e[tag=br.ore,dx=39,dy=160,dz=44]
execute positioned ~-82 0 ~158 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=44]
execute positioned ~-82 0 ~158 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=44]
execute positioned ~-82 0 ~158 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=44]
execute positioned ~-82 0 ~158 run kill @e[tag=oa.gim,dx=39,dy=160,dz=44]
execute positioned ~-82 0 ~158 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=44]
execute positioned ~-82 0 ~158 run kill @e[tag=oa.isle,dx=39,dy=160,dz=44]
