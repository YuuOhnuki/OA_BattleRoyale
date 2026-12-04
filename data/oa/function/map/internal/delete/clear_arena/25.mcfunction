# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-2 0 ~-122 ~37 19 ~-83 minecraft:air
fill ~-2 20 ~-122 ~37 39 ~-83 minecraft:air
fill ~-2 40 ~-122 ~37 59 ~-83 minecraft:air
fill ~-2 60 ~-122 ~37 79 ~-83 minecraft:air
fill ~-2 80 ~-122 ~37 99 ~-83 minecraft:air
fill ~-2 100 ~-122 ~37 119 ~-83 minecraft:air
fill ~-2 120 ~-122 ~37 139 ~-83 minecraft:air
fill ~-2 140 ~-122 ~37 159 ~-83 minecraft:air
fill ~-2 160 ~-122 ~37 160 ~-83 minecraft:air
execute positioned ~-2 0 ~-122 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-122 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-122 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-122 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-122 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-122 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-122 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-122 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
