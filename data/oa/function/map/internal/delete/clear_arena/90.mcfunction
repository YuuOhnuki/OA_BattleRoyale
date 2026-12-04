# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-202 0 ~158 ~-163 17 ~202 minecraft:air
fill ~-202 18 ~158 ~-163 35 ~202 minecraft:air
fill ~-202 36 ~158 ~-163 53 ~202 minecraft:air
fill ~-202 54 ~158 ~-163 71 ~202 minecraft:air
fill ~-202 72 ~158 ~-163 89 ~202 minecraft:air
fill ~-202 90 ~158 ~-163 107 ~202 minecraft:air
fill ~-202 108 ~158 ~-163 125 ~202 minecraft:air
fill ~-202 126 ~158 ~-163 143 ~202 minecraft:air
fill ~-202 144 ~158 ~-163 160 ~202 minecraft:air
execute positioned ~-202 0 ~158 run kill @e[tag=br.chest,dx=39,dy=160,dz=44]
execute positioned ~-202 0 ~158 run kill @e[tag=br.ore,dx=39,dy=160,dz=44]
execute positioned ~-202 0 ~158 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=44]
execute positioned ~-202 0 ~158 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=44]
execute positioned ~-202 0 ~158 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=44]
execute positioned ~-202 0 ~158 run kill @e[tag=oa.gim,dx=39,dy=160,dz=44]
execute positioned ~-202 0 ~158 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=44]
execute positioned ~-202 0 ~158 run kill @e[tag=oa.isle,dx=39,dy=160,dz=44]
