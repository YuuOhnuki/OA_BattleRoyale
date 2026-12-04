# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~158 0 ~-202 ~202 17 ~-163 minecraft:air
fill ~158 18 ~-202 ~202 35 ~-163 minecraft:air
fill ~158 36 ~-202 ~202 53 ~-163 minecraft:air
fill ~158 54 ~-202 ~202 71 ~-163 minecraft:air
fill ~158 72 ~-202 ~202 89 ~-163 minecraft:air
fill ~158 90 ~-202 ~202 107 ~-163 minecraft:air
fill ~158 108 ~-202 ~202 125 ~-163 minecraft:air
fill ~158 126 ~-202 ~202 143 ~-163 minecraft:air
fill ~158 144 ~-202 ~202 160 ~-163 minecraft:air
execute positioned ~158 0 ~-202 run kill @e[tag=br.chest,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-202 run kill @e[tag=br.ore,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-202 run kill @e[tag=br.matchloot,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-202 run kill @e[tag=br.supply_wait,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-202 run kill @e[tag=br.supply_crate,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-202 run kill @e[tag=oa.gim,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-202 run kill @e[tag=oa.mdeco,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~-202 run kill @e[tag=oa.isle,dx=44,dy=160,dz=39]
