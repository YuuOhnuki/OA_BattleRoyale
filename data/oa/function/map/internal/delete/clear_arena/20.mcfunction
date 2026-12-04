# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-202 0 ~-122 ~-163 19 ~-83 minecraft:air
fill ~-202 20 ~-122 ~-163 39 ~-83 minecraft:air
fill ~-202 40 ~-122 ~-163 59 ~-83 minecraft:air
fill ~-202 60 ~-122 ~-163 79 ~-83 minecraft:air
fill ~-202 80 ~-122 ~-163 99 ~-83 minecraft:air
fill ~-202 100 ~-122 ~-163 119 ~-83 minecraft:air
fill ~-202 120 ~-122 ~-163 139 ~-83 minecraft:air
fill ~-202 140 ~-122 ~-163 159 ~-83 minecraft:air
fill ~-202 160 ~-122 ~-163 160 ~-83 minecraft:air
execute positioned ~-202 0 ~-122 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-122 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-122 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-122 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-122 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-122 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-122 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-122 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
