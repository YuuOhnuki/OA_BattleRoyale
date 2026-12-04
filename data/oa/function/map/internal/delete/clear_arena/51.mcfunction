# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-160 0 ~0 ~-121 19 ~39 minecraft:air
fill ~-160 20 ~0 ~-121 39 ~39 minecraft:air
fill ~-160 40 ~0 ~-121 59 ~39 minecraft:air
fill ~-160 60 ~0 ~-121 79 ~39 minecraft:air
fill ~-160 80 ~0 ~-121 99 ~39 minecraft:air
fill ~-160 100 ~0 ~-121 119 ~39 minecraft:air
fill ~-160 120 ~0 ~-121 139 ~39 minecraft:air
fill ~-160 140 ~0 ~-121 159 ~39 minecraft:air
fill ~-160 160 ~0 ~-121 160 ~39 minecraft:air
execute positioned ~-160 0 ~0 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~0 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~0 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~0 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~0 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~0 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~0 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-160 0 ~0 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
