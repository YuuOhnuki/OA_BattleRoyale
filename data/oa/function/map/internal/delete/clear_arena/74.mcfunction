# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-42 0 ~78 ~-3 19 ~117 minecraft:air
fill ~-42 20 ~78 ~-3 39 ~117 minecraft:air
fill ~-42 40 ~78 ~-3 59 ~117 minecraft:air
fill ~-42 60 ~78 ~-3 79 ~117 minecraft:air
fill ~-42 80 ~78 ~-3 99 ~117 minecraft:air
fill ~-42 100 ~78 ~-3 119 ~117 minecraft:air
fill ~-42 120 ~78 ~-3 139 ~117 minecraft:air
fill ~-42 140 ~78 ~-3 159 ~117 minecraft:air
fill ~-42 160 ~78 ~-3 160 ~117 minecraft:air
execute positioned ~-42 0 ~78 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~78 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~78 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~78 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~78 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~78 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~78 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-42 0 ~78 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
