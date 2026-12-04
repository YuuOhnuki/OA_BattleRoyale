# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-2 0 ~158 ~37 17 ~202 minecraft:air
fill ~-2 18 ~158 ~37 35 ~202 minecraft:air
fill ~-2 36 ~158 ~37 53 ~202 minecraft:air
fill ~-2 54 ~158 ~37 71 ~202 minecraft:air
fill ~-2 72 ~158 ~37 89 ~202 minecraft:air
fill ~-2 90 ~158 ~37 107 ~202 minecraft:air
fill ~-2 108 ~158 ~37 125 ~202 minecraft:air
fill ~-2 126 ~158 ~37 143 ~202 minecraft:air
fill ~-2 144 ~158 ~37 160 ~202 minecraft:air
execute positioned ~-2 0 ~158 run kill @e[tag=br.chest,dx=39,dy=160,dz=44]
execute positioned ~-2 0 ~158 run kill @e[tag=br.ore,dx=39,dy=160,dz=44]
execute positioned ~-2 0 ~158 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=44]
execute positioned ~-2 0 ~158 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=44]
execute positioned ~-2 0 ~158 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=44]
execute positioned ~-2 0 ~158 run kill @e[tag=oa.gim,dx=39,dy=160,dz=44]
execute positioned ~-2 0 ~158 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=44]
execute positioned ~-2 0 ~158 run kill @e[tag=oa.isle,dx=39,dy=160,dz=44]
