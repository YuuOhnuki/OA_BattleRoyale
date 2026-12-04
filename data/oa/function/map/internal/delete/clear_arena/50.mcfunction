# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-202 0 ~-2 ~-163 19 ~37 minecraft:air
fill ~-202 20 ~-2 ~-163 39 ~37 minecraft:air
fill ~-202 40 ~-2 ~-163 59 ~37 minecraft:air
fill ~-202 60 ~-2 ~-163 79 ~37 minecraft:air
fill ~-202 80 ~-2 ~-163 99 ~37 minecraft:air
fill ~-202 100 ~-2 ~-163 119 ~37 minecraft:air
fill ~-202 120 ~-2 ~-163 139 ~37 minecraft:air
fill ~-202 140 ~-2 ~-163 159 ~37 minecraft:air
fill ~-202 160 ~-2 ~-163 160 ~37 minecraft:air
execute positioned ~-202 0 ~-2 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-2 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-2 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-2 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-2 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-2 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-2 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-2 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
