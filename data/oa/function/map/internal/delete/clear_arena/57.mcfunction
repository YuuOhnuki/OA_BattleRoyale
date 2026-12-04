# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~78 0 ~-2 ~117 19 ~37 minecraft:air
fill ~78 20 ~-2 ~117 39 ~37 minecraft:air
fill ~78 40 ~-2 ~117 59 ~37 minecraft:air
fill ~78 60 ~-2 ~117 79 ~37 minecraft:air
fill ~78 80 ~-2 ~117 99 ~37 minecraft:air
fill ~78 100 ~-2 ~117 119 ~37 minecraft:air
fill ~78 120 ~-2 ~117 139 ~37 minecraft:air
fill ~78 140 ~-2 ~117 159 ~37 minecraft:air
fill ~78 160 ~-2 ~117 160 ~37 minecraft:air
execute positioned ~78 0 ~-2 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-2 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-2 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-2 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-2 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-2 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-2 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-2 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
