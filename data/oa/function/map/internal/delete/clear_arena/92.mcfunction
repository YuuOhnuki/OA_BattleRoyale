# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-122 0 ~158 ~-83 17 ~202 minecraft:air
fill ~-122 18 ~158 ~-83 35 ~202 minecraft:air
fill ~-122 36 ~158 ~-83 53 ~202 minecraft:air
fill ~-122 54 ~158 ~-83 71 ~202 minecraft:air
fill ~-122 72 ~158 ~-83 89 ~202 minecraft:air
fill ~-122 90 ~158 ~-83 107 ~202 minecraft:air
fill ~-122 108 ~158 ~-83 125 ~202 minecraft:air
fill ~-122 126 ~158 ~-83 143 ~202 minecraft:air
fill ~-122 144 ~158 ~-83 160 ~202 minecraft:air
execute positioned ~-122 0 ~158 run kill @e[tag=br.chest,dx=39,dy=160,dz=44]
execute positioned ~-122 0 ~158 run kill @e[tag=br.ore,dx=39,dy=160,dz=44]
execute positioned ~-122 0 ~158 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=44]
execute positioned ~-122 0 ~158 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=44]
execute positioned ~-122 0 ~158 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=44]
execute positioned ~-122 0 ~158 run kill @e[tag=oa.gim,dx=39,dy=160,dz=44]
execute positioned ~-122 0 ~158 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=44]
execute positioned ~-122 0 ~158 run kill @e[tag=oa.isle,dx=39,dy=160,dz=44]
