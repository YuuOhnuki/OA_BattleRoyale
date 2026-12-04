# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~118 0 ~158 ~157 17 ~202 minecraft:air
fill ~118 18 ~158 ~157 35 ~202 minecraft:air
fill ~118 36 ~158 ~157 53 ~202 minecraft:air
fill ~118 54 ~158 ~157 71 ~202 minecraft:air
fill ~118 72 ~158 ~157 89 ~202 minecraft:air
fill ~118 90 ~158 ~157 107 ~202 minecraft:air
fill ~118 108 ~158 ~157 125 ~202 minecraft:air
fill ~118 126 ~158 ~157 143 ~202 minecraft:air
fill ~118 144 ~158 ~157 160 ~202 minecraft:air
execute positioned ~118 0 ~158 run kill @e[tag=br.chest,dx=39,dy=160,dz=44]
execute positioned ~118 0 ~158 run kill @e[tag=br.ore,dx=39,dy=160,dz=44]
execute positioned ~118 0 ~158 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=44]
execute positioned ~118 0 ~158 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=44]
execute positioned ~118 0 ~158 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=44]
execute positioned ~118 0 ~158 run kill @e[tag=oa.gim,dx=39,dy=160,dz=44]
execute positioned ~118 0 ~158 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=44]
execute positioned ~118 0 ~158 run kill @e[tag=oa.isle,dx=39,dy=160,dz=44]
