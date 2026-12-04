# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~0 0 ~120 ~39 19 ~159 minecraft:air
fill ~0 20 ~120 ~39 39 ~159 minecraft:air
fill ~0 40 ~120 ~39 59 ~159 minecraft:air
fill ~0 60 ~120 ~39 79 ~159 minecraft:air
fill ~0 80 ~120 ~39 99 ~159 minecraft:air
fill ~0 100 ~120 ~39 119 ~159 minecraft:air
fill ~0 120 ~120 ~39 139 ~159 minecraft:air
fill ~0 140 ~120 ~39 159 ~159 minecraft:air
fill ~0 160 ~120 ~39 160 ~159 minecraft:air
execute positioned ~0 0 ~120 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~120 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~120 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~120 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~120 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~120 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~120 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~120 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
