# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~78 0 ~-42 ~117 19 ~-3 minecraft:air
fill ~78 20 ~-42 ~117 39 ~-3 minecraft:air
fill ~78 40 ~-42 ~117 59 ~-3 minecraft:air
fill ~78 60 ~-42 ~117 79 ~-3 minecraft:air
fill ~78 80 ~-42 ~117 99 ~-3 minecraft:air
fill ~78 100 ~-42 ~117 119 ~-3 minecraft:air
fill ~78 120 ~-42 ~117 139 ~-3 minecraft:air
fill ~78 140 ~-42 ~117 159 ~-3 minecraft:air
fill ~78 160 ~-42 ~117 160 ~-3 minecraft:air
execute positioned ~78 0 ~-42 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-42 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-42 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-42 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-42 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-42 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-42 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-42 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
