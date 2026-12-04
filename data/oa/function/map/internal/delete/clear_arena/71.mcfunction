# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-162 0 ~78 ~-123 19 ~117 minecraft:air
fill ~-162 20 ~78 ~-123 39 ~117 minecraft:air
fill ~-162 40 ~78 ~-123 59 ~117 minecraft:air
fill ~-162 60 ~78 ~-123 79 ~117 minecraft:air
fill ~-162 80 ~78 ~-123 99 ~117 minecraft:air
fill ~-162 100 ~78 ~-123 119 ~117 minecraft:air
fill ~-162 120 ~78 ~-123 139 ~117 minecraft:air
fill ~-162 140 ~78 ~-123 159 ~117 minecraft:air
fill ~-162 160 ~78 ~-123 160 ~117 minecraft:air
execute positioned ~-162 0 ~78 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~78 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~78 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~78 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~78 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~78 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~78 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~78 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
