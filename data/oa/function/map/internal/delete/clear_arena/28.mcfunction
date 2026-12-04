# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~120 0 ~-120 ~159 19 ~-81 minecraft:air
fill ~120 20 ~-120 ~159 39 ~-81 minecraft:air
fill ~120 40 ~-120 ~159 59 ~-81 minecraft:air
fill ~120 60 ~-120 ~159 79 ~-81 minecraft:air
fill ~120 80 ~-120 ~159 99 ~-81 minecraft:air
fill ~120 100 ~-120 ~159 119 ~-81 minecraft:air
fill ~120 120 ~-120 ~159 139 ~-81 minecraft:air
fill ~120 140 ~-120 ~159 159 ~-81 minecraft:air
fill ~120 160 ~-120 ~159 160 ~-81 minecraft:air
execute positioned ~120 0 ~-120 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~120 0 ~-120 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~120 0 ~-120 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~120 0 ~-120 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~120 0 ~-120 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~120 0 ~-120 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~120 0 ~-120 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~120 0 ~-120 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
