# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~0 0 ~-160 ~39 19 ~-121 minecraft:air
fill ~0 20 ~-160 ~39 39 ~-121 minecraft:air
fill ~0 40 ~-160 ~39 59 ~-121 minecraft:air
fill ~0 60 ~-160 ~39 79 ~-121 minecraft:air
fill ~0 80 ~-160 ~39 99 ~-121 minecraft:air
fill ~0 100 ~-160 ~39 119 ~-121 minecraft:air
fill ~0 120 ~-160 ~39 139 ~-121 minecraft:air
fill ~0 140 ~-160 ~39 159 ~-121 minecraft:air
fill ~0 160 ~-160 ~39 160 ~-121 minecraft:air
execute positioned ~0 0 ~-160 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~-160 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~-160 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~-160 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~-160 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~-160 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~-160 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~-160 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
