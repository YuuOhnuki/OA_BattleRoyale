# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~78 0 ~-162 ~117 19 ~-123 minecraft:air
fill ~78 20 ~-162 ~117 39 ~-123 minecraft:air
fill ~78 40 ~-162 ~117 59 ~-123 minecraft:air
fill ~78 60 ~-162 ~117 79 ~-123 minecraft:air
fill ~78 80 ~-162 ~117 99 ~-123 minecraft:air
fill ~78 100 ~-162 ~117 119 ~-123 minecraft:air
fill ~78 120 ~-162 ~117 139 ~-123 minecraft:air
fill ~78 140 ~-162 ~117 159 ~-123 minecraft:air
fill ~78 160 ~-162 ~117 160 ~-123 minecraft:air
execute positioned ~78 0 ~-162 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-162 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-162 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-162 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-162 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-162 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-162 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-162 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
