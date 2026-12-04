# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-2 0 ~-2 ~37 19 ~37 minecraft:air
fill ~-2 20 ~-2 ~37 39 ~37 minecraft:air
fill ~-2 40 ~-2 ~37 59 ~37 minecraft:air
fill ~-2 60 ~-2 ~37 79 ~37 minecraft:air
fill ~-2 80 ~-2 ~37 99 ~37 minecraft:air
fill ~-2 100 ~-2 ~37 119 ~37 minecraft:air
fill ~-2 120 ~-2 ~37 139 ~37 minecraft:air
fill ~-2 140 ~-2 ~37 159 ~37 minecraft:air
fill ~-2 160 ~-2 ~37 160 ~37 minecraft:air
execute positioned ~-2 0 ~-2 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-2 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-2 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-2 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-2 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-2 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-2 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-2 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
