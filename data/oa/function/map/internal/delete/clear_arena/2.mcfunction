# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-122 0 ~-202 ~-83 19 ~-163 minecraft:air
fill ~-122 20 ~-202 ~-83 39 ~-163 minecraft:air
fill ~-122 40 ~-202 ~-83 59 ~-163 minecraft:air
fill ~-122 60 ~-202 ~-83 79 ~-163 minecraft:air
fill ~-122 80 ~-202 ~-83 99 ~-163 minecraft:air
fill ~-122 100 ~-202 ~-83 119 ~-163 minecraft:air
fill ~-122 120 ~-202 ~-83 139 ~-163 minecraft:air
fill ~-122 140 ~-202 ~-83 159 ~-163 minecraft:air
fill ~-122 160 ~-202 ~-83 160 ~-163 minecraft:air
execute positioned ~-122 0 ~-202 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-202 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-202 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-202 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-202 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-202 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-202 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~-202 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
