# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-202 0 ~-82 ~-163 19 ~-43 minecraft:air
fill ~-202 20 ~-82 ~-163 39 ~-43 minecraft:air
fill ~-202 40 ~-82 ~-163 59 ~-43 minecraft:air
fill ~-202 60 ~-82 ~-163 79 ~-43 minecraft:air
fill ~-202 80 ~-82 ~-163 99 ~-43 minecraft:air
fill ~-202 100 ~-82 ~-163 119 ~-43 minecraft:air
fill ~-202 120 ~-82 ~-163 139 ~-43 minecraft:air
fill ~-202 140 ~-82 ~-163 159 ~-43 minecraft:air
fill ~-202 160 ~-82 ~-163 160 ~-43 minecraft:air
execute positioned ~-202 0 ~-82 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-82 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-82 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-82 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-82 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-82 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-82 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~-82 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
