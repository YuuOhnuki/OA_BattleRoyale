# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~158 0 ~118 ~202 17 ~157 minecraft:air
fill ~158 18 ~118 ~202 35 ~157 minecraft:air
fill ~158 36 ~118 ~202 53 ~157 minecraft:air
fill ~158 54 ~118 ~202 71 ~157 minecraft:air
fill ~158 72 ~118 ~202 89 ~157 minecraft:air
fill ~158 90 ~118 ~202 107 ~157 minecraft:air
fill ~158 108 ~118 ~202 125 ~157 minecraft:air
fill ~158 126 ~118 ~202 143 ~157 minecraft:air
fill ~158 144 ~118 ~202 160 ~157 minecraft:air
execute positioned ~158 0 ~118 run kill @e[tag=br.chest,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~118 run kill @e[tag=br.ore,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~118 run kill @e[tag=br.matchloot,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~118 run kill @e[tag=br.supply_wait,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~118 run kill @e[tag=br.supply_crate,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~118 run kill @e[tag=oa.gim,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~118 run kill @e[tag=oa.mdeco,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~118 run kill @e[tag=oa.isle,dx=44,dy=160,dz=39]
