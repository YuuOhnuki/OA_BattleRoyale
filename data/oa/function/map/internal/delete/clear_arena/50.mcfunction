# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-200 0 ~0 ~-161 19 ~39 minecraft:air
fill ~-200 20 ~0 ~-161 39 ~39 minecraft:air
fill ~-200 40 ~0 ~-161 59 ~39 minecraft:air
fill ~-200 60 ~0 ~-161 79 ~39 minecraft:air
fill ~-200 80 ~0 ~-161 99 ~39 minecraft:air
fill ~-200 100 ~0 ~-161 119 ~39 minecraft:air
fill ~-200 120 ~0 ~-161 139 ~39 minecraft:air
fill ~-200 140 ~0 ~-161 159 ~39 minecraft:air
fill ~-200 160 ~0 ~-161 160 ~39 minecraft:air
execute positioned ~-200 0 ~0 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~0 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~0 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~0 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~0 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~0 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~0 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-200 0 ~0 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
