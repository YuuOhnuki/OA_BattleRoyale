# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-202 0 ~78 ~-163 19 ~117 minecraft:air
fill ~-202 20 ~78 ~-163 39 ~117 minecraft:air
fill ~-202 40 ~78 ~-163 59 ~117 minecraft:air
fill ~-202 60 ~78 ~-163 79 ~117 minecraft:air
fill ~-202 80 ~78 ~-163 99 ~117 minecraft:air
fill ~-202 100 ~78 ~-163 119 ~117 minecraft:air
fill ~-202 120 ~78 ~-163 139 ~117 minecraft:air
fill ~-202 140 ~78 ~-163 159 ~117 minecraft:air
fill ~-202 160 ~78 ~-163 160 ~117 minecraft:air
execute positioned ~-202 0 ~78 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~78 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~78 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~78 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~78 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~78 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~78 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~78 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
