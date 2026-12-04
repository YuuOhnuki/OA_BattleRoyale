# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~78 0 ~-202 ~117 19 ~-163 minecraft:air
fill ~78 20 ~-202 ~117 39 ~-163 minecraft:air
fill ~78 40 ~-202 ~117 59 ~-163 minecraft:air
fill ~78 60 ~-202 ~117 79 ~-163 minecraft:air
fill ~78 80 ~-202 ~117 99 ~-163 minecraft:air
fill ~78 100 ~-202 ~117 119 ~-163 minecraft:air
fill ~78 120 ~-202 ~117 139 ~-163 minecraft:air
fill ~78 140 ~-202 ~117 159 ~-163 minecraft:air
fill ~78 160 ~-202 ~117 160 ~-163 minecraft:air
execute positioned ~78 0 ~-202 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-202 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-202 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-202 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-202 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-202 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-202 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~-202 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
