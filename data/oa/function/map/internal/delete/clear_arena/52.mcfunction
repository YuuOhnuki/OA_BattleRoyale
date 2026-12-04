# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-120 0 ~0 ~-81 19 ~39 minecraft:air
fill ~-120 20 ~0 ~-81 39 ~39 minecraft:air
fill ~-120 40 ~0 ~-81 59 ~39 minecraft:air
fill ~-120 60 ~0 ~-81 79 ~39 minecraft:air
fill ~-120 80 ~0 ~-81 99 ~39 minecraft:air
fill ~-120 100 ~0 ~-81 119 ~39 minecraft:air
fill ~-120 120 ~0 ~-81 139 ~39 minecraft:air
fill ~-120 140 ~0 ~-81 159 ~39 minecraft:air
fill ~-120 160 ~0 ~-81 160 ~39 minecraft:air
execute positioned ~-120 0 ~0 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~0 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~0 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~0 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~0 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~0 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~0 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-120 0 ~0 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
