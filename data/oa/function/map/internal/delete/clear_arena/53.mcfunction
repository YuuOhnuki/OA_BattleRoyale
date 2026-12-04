# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-80 0 ~0 ~-41 19 ~39 minecraft:air
fill ~-80 20 ~0 ~-41 39 ~39 minecraft:air
fill ~-80 40 ~0 ~-41 59 ~39 minecraft:air
fill ~-80 60 ~0 ~-41 79 ~39 minecraft:air
fill ~-80 80 ~0 ~-41 99 ~39 minecraft:air
fill ~-80 100 ~0 ~-41 119 ~39 minecraft:air
fill ~-80 120 ~0 ~-41 139 ~39 minecraft:air
fill ~-80 140 ~0 ~-41 159 ~39 minecraft:air
fill ~-80 160 ~0 ~-41 160 ~39 minecraft:air
execute positioned ~-80 0 ~0 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~0 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~0 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~0 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~0 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~0 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~0 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-80 0 ~0 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
