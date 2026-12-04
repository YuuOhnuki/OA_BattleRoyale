# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~158 0 ~-42 ~202 17 ~-3 minecraft:air
fill ~158 18 ~-42 ~202 35 ~-3 minecraft:air
fill ~158 36 ~-42 ~202 53 ~-3 minecraft:air
fill ~158 54 ~-42 ~202 71 ~-3 minecraft:air
fill ~158 72 ~-42 ~202 89 ~-3 minecraft:air
fill ~158 90 ~-42 ~202 107 ~-3 minecraft:air
fill ~158 108 ~-42 ~202 125 ~-3 minecraft:air
fill ~158 126 ~-42 ~202 143 ~-3 minecraft:air
fill ~158 144 ~-42 ~202 160 ~-3 minecraft:air
execute positioned ~158 0 ~-42 run kill @e[tag=br.chest,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-42 run kill @e[tag=br.ore,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-42 run kill @e[tag=br.matchloot,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-42 run kill @e[tag=br.supply_wait,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-42 run kill @e[tag=br.supply_crate,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-42 run kill @e[tag=oa.gim,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-42 run kill @e[tag=oa.mdeco,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-42 run kill @e[tag=oa.isle,dx=44,dy=160,dz=39]
