# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~118 0 ~78 ~157 19 ~117 minecraft:air
fill ~118 20 ~78 ~157 39 ~117 minecraft:air
fill ~118 40 ~78 ~157 59 ~117 minecraft:air
fill ~118 60 ~78 ~157 79 ~117 minecraft:air
fill ~118 80 ~78 ~157 99 ~117 minecraft:air
fill ~118 100 ~78 ~157 119 ~117 minecraft:air
fill ~118 120 ~78 ~157 139 ~117 minecraft:air
fill ~118 140 ~78 ~157 159 ~117 minecraft:air
fill ~118 160 ~78 ~157 160 ~117 minecraft:air
execute positioned ~118 0 ~78 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~78 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~78 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~78 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~78 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~78 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~78 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~118 0 ~78 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
