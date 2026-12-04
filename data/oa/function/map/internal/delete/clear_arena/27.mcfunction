# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~78 0 ~-122 ~117 19 ~-83 minecraft:air
fill ~78 20 ~-122 ~117 39 ~-83 minecraft:air
fill ~78 40 ~-122 ~117 59 ~-83 minecraft:air
fill ~78 60 ~-122 ~117 79 ~-83 minecraft:air
fill ~78 80 ~-122 ~117 99 ~-83 minecraft:air
fill ~78 100 ~-122 ~117 119 ~-83 minecraft:air
fill ~78 120 ~-122 ~117 139 ~-83 minecraft:air
fill ~78 140 ~-122 ~117 159 ~-83 minecraft:air
fill ~78 160 ~-122 ~117 160 ~-83 minecraft:air
execute positioned ~78 0 ~-122 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-122 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-122 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-122 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-122 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-122 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-122 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-122 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
