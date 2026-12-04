# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~0 0 ~-200 ~39 19 ~-161 minecraft:air
fill ~0 20 ~-200 ~39 39 ~-161 minecraft:air
fill ~0 40 ~-200 ~39 59 ~-161 minecraft:air
fill ~0 60 ~-200 ~39 79 ~-161 minecraft:air
fill ~0 80 ~-200 ~39 99 ~-161 minecraft:air
fill ~0 100 ~-200 ~39 119 ~-161 minecraft:air
fill ~0 120 ~-200 ~39 139 ~-161 minecraft:air
fill ~0 140 ~-200 ~39 159 ~-161 minecraft:air
fill ~0 160 ~-200 ~39 160 ~-161 minecraft:air
execute positioned ~0 0 ~-200 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~-200 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~-200 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~-200 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~-200 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~-200 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~-200 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~-200 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
