# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-202 0 ~-42 ~-163 19 ~-3 minecraft:air
fill ~-202 20 ~-42 ~-163 39 ~-3 minecraft:air
fill ~-202 40 ~-42 ~-163 59 ~-3 minecraft:air
fill ~-202 60 ~-42 ~-163 79 ~-3 minecraft:air
fill ~-202 80 ~-42 ~-163 99 ~-3 minecraft:air
fill ~-202 100 ~-42 ~-163 119 ~-3 minecraft:air
fill ~-202 120 ~-42 ~-163 139 ~-3 minecraft:air
fill ~-202 140 ~-42 ~-163 159 ~-3 minecraft:air
fill ~-202 160 ~-42 ~-163 160 ~-3 minecraft:air
execute positioned ~-202 0 ~-42 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-42 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-42 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-42 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-42 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-42 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-42 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-42 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
