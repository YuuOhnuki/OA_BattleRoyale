# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~158 0 ~-122 ~202 17 ~-83 minecraft:air
fill ~158 18 ~-122 ~202 35 ~-83 minecraft:air
fill ~158 36 ~-122 ~202 53 ~-83 minecraft:air
fill ~158 54 ~-122 ~202 71 ~-83 minecraft:air
fill ~158 72 ~-122 ~202 89 ~-83 minecraft:air
fill ~158 90 ~-122 ~202 107 ~-83 minecraft:air
fill ~158 108 ~-122 ~202 125 ~-83 minecraft:air
fill ~158 126 ~-122 ~202 143 ~-83 minecraft:air
fill ~158 144 ~-122 ~202 160 ~-83 minecraft:air
execute positioned ~158 0 ~-122 run kill @e[tag=br.chest,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-122 run kill @e[tag=br.ore,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-122 run kill @e[tag=br.matchloot,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-122 run kill @e[tag=br.supply_wait,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-122 run kill @e[tag=br.supply_crate,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-122 run kill @e[tag=oa.gim,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-122 run kill @e[tag=oa.mdeco,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-122 run kill @e[tag=oa.isle,dx=44,dy=160,dz=39]
