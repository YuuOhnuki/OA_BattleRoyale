# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~118 0 ~-202 ~157 19 ~-163 minecraft:air
fill ~118 20 ~-202 ~157 39 ~-163 minecraft:air
fill ~118 40 ~-202 ~157 59 ~-163 minecraft:air
fill ~118 60 ~-202 ~157 79 ~-163 minecraft:air
fill ~118 80 ~-202 ~157 99 ~-163 minecraft:air
fill ~118 100 ~-202 ~157 119 ~-163 minecraft:air
fill ~118 120 ~-202 ~157 139 ~-163 minecraft:air
fill ~118 140 ~-202 ~157 159 ~-163 minecraft:air
fill ~118 160 ~-202 ~157 160 ~-163 minecraft:air
execute positioned ~118 0 ~-202 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-202 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-202 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-202 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-202 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-202 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-202 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~-202 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
