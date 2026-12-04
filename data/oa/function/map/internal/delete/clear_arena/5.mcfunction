# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-2 0 ~-202 ~37 19 ~-163 minecraft:air
fill ~-2 20 ~-202 ~37 39 ~-163 minecraft:air
fill ~-2 40 ~-202 ~37 59 ~-163 minecraft:air
fill ~-2 60 ~-202 ~37 79 ~-163 minecraft:air
fill ~-2 80 ~-202 ~37 99 ~-163 minecraft:air
fill ~-2 100 ~-202 ~37 119 ~-163 minecraft:air
fill ~-2 120 ~-202 ~37 139 ~-163 minecraft:air
fill ~-2 140 ~-202 ~37 159 ~-163 minecraft:air
fill ~-2 160 ~-202 ~37 160 ~-163 minecraft:air
execute positioned ~-2 0 ~-202 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-202 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-202 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-202 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-202 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-202 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-202 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~-202 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
