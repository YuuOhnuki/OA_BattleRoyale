# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-42 0 ~-202 ~-3 19 ~-163 minecraft:air
fill ~-42 20 ~-202 ~-3 39 ~-163 minecraft:air
fill ~-42 40 ~-202 ~-3 59 ~-163 minecraft:air
fill ~-42 60 ~-202 ~-3 79 ~-163 minecraft:air
fill ~-42 80 ~-202 ~-3 99 ~-163 minecraft:air
fill ~-42 100 ~-202 ~-3 119 ~-163 minecraft:air
fill ~-42 120 ~-202 ~-3 139 ~-163 minecraft:air
fill ~-42 140 ~-202 ~-3 159 ~-163 minecraft:air
fill ~-42 160 ~-202 ~-3 160 ~-163 minecraft:air
execute positioned ~-42 0 ~-202 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-202 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-202 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-202 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-202 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-202 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-202 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~-202 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
