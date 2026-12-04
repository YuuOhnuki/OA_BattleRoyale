# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~158 0 ~-2 ~202 17 ~37 minecraft:air
fill ~158 18 ~-2 ~202 35 ~37 minecraft:air
fill ~158 36 ~-2 ~202 53 ~37 minecraft:air
fill ~158 54 ~-2 ~202 71 ~37 minecraft:air
fill ~158 72 ~-2 ~202 89 ~37 minecraft:air
fill ~158 90 ~-2 ~202 107 ~37 minecraft:air
fill ~158 108 ~-2 ~202 125 ~37 minecraft:air
fill ~158 126 ~-2 ~202 143 ~37 minecraft:air
fill ~158 144 ~-2 ~202 160 ~37 minecraft:air
execute positioned ~158 0 ~-2 run kill @e[tag=br.chest,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-2 run kill @e[tag=br.ore,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-2 run kill @e[tag=br.matchloot,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-2 run kill @e[tag=br.supply_wait,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-2 run kill @e[tag=br.supply_crate,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-2 run kill @e[tag=oa.gim,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-2 run kill @e[tag=oa.mdeco,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-2 run kill @e[tag=oa.isle,dx=44,dy=160,dz=39]
