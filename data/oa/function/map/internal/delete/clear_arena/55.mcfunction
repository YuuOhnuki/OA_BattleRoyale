# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~0 0 ~0 ~39 19 ~39 minecraft:air
fill ~0 20 ~0 ~39 39 ~39 minecraft:air
fill ~0 40 ~0 ~39 59 ~39 minecraft:air
fill ~0 60 ~0 ~39 79 ~39 minecraft:air
fill ~0 80 ~0 ~39 99 ~39 minecraft:air
fill ~0 100 ~0 ~39 119 ~39 minecraft:air
fill ~0 120 ~0 ~39 139 ~39 minecraft:air
fill ~0 140 ~0 ~39 159 ~39 minecraft:air
fill ~0 160 ~0 ~39 160 ~39 minecraft:air
execute positioned ~0 0 ~0 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~0 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~0 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~0 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~0 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~0 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~0 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~0 0 ~0 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
