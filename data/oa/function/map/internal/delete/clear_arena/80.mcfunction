# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-202 0 ~118 ~-163 19 ~157 minecraft:air
fill ~-202 20 ~118 ~-163 39 ~157 minecraft:air
fill ~-202 40 ~118 ~-163 59 ~157 minecraft:air
fill ~-202 60 ~118 ~-163 79 ~157 minecraft:air
fill ~-202 80 ~118 ~-163 99 ~157 minecraft:air
fill ~-202 100 ~118 ~-163 119 ~157 minecraft:air
fill ~-202 120 ~118 ~-163 139 ~157 minecraft:air
fill ~-202 140 ~118 ~-163 159 ~157 minecraft:air
fill ~-202 160 ~118 ~-163 160 ~157 minecraft:air
execute positioned ~-202 0 ~118 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~118 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~118 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~118 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~118 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~118 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~118 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~118 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
