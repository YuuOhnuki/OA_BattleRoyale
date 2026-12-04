# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~158 0 ~-82 ~202 17 ~-43 minecraft:air
fill ~158 18 ~-82 ~202 35 ~-43 minecraft:air
fill ~158 36 ~-82 ~202 53 ~-43 minecraft:air
fill ~158 54 ~-82 ~202 71 ~-43 minecraft:air
fill ~158 72 ~-82 ~202 89 ~-43 minecraft:air
fill ~158 90 ~-82 ~202 107 ~-43 minecraft:air
fill ~158 108 ~-82 ~202 125 ~-43 minecraft:air
fill ~158 126 ~-82 ~202 143 ~-43 minecraft:air
fill ~158 144 ~-82 ~202 160 ~-43 minecraft:air
execute positioned ~158 0 ~-82 run kill @e[tag=br.chest,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-82 run kill @e[tag=br.ore,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-82 run kill @e[tag=br.matchloot,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-82 run kill @e[tag=br.supply_wait,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-82 run kill @e[tag=br.supply_crate,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-82 run kill @e[tag=oa.gim,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-82 run kill @e[tag=oa.mdeco,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-82 run kill @e[tag=oa.isle,dx=44,dy=160,dz=39]
