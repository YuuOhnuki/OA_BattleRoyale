# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-202 0 ~-202 ~-163 19 ~-163 minecraft:air
fill ~-202 20 ~-202 ~-163 39 ~-163 minecraft:air
fill ~-202 40 ~-202 ~-163 59 ~-163 minecraft:air
fill ~-202 60 ~-202 ~-163 79 ~-163 minecraft:air
fill ~-202 80 ~-202 ~-163 99 ~-163 minecraft:air
fill ~-202 100 ~-202 ~-163 119 ~-163 minecraft:air
fill ~-202 120 ~-202 ~-163 139 ~-163 minecraft:air
fill ~-202 140 ~-202 ~-163 159 ~-163 minecraft:air
fill ~-202 160 ~-202 ~-163 160 ~-163 minecraft:air
execute positioned ~-202 0 ~-202 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-202 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-202 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-202 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-202 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-202 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-202 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-202 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
