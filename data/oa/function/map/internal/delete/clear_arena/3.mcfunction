# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-82 0 ~-202 ~-43 19 ~-163 minecraft:air
fill ~-82 20 ~-202 ~-43 39 ~-163 minecraft:air
fill ~-82 40 ~-202 ~-43 59 ~-163 minecraft:air
fill ~-82 60 ~-202 ~-43 79 ~-163 minecraft:air
fill ~-82 80 ~-202 ~-43 99 ~-163 minecraft:air
fill ~-82 100 ~-202 ~-43 119 ~-163 minecraft:air
fill ~-82 120 ~-202 ~-43 139 ~-163 minecraft:air
fill ~-82 140 ~-202 ~-43 159 ~-163 minecraft:air
fill ~-82 160 ~-202 ~-43 160 ~-163 minecraft:air
execute positioned ~-82 0 ~-202 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-202 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-202 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-202 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-202 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-202 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-202 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-82 0 ~-202 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
