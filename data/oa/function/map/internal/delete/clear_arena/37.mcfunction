# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~78 0 ~-82 ~117 19 ~-43 minecraft:air
fill ~78 20 ~-82 ~117 39 ~-43 minecraft:air
fill ~78 40 ~-82 ~117 59 ~-43 minecraft:air
fill ~78 60 ~-82 ~117 79 ~-43 minecraft:air
fill ~78 80 ~-82 ~117 99 ~-43 minecraft:air
fill ~78 100 ~-82 ~117 119 ~-43 minecraft:air
fill ~78 120 ~-82 ~117 139 ~-43 minecraft:air
fill ~78 140 ~-82 ~117 159 ~-43 minecraft:air
fill ~78 160 ~-82 ~117 160 ~-43 minecraft:air
execute positioned ~78 0 ~-82 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-82 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-82 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-82 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-82 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-82 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-82 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-82 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
