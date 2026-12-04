# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~78 0 ~118 ~117 19 ~157 minecraft:air
fill ~78 20 ~118 ~117 39 ~157 minecraft:air
fill ~78 40 ~118 ~117 59 ~157 minecraft:air
fill ~78 60 ~118 ~117 79 ~157 minecraft:air
fill ~78 80 ~118 ~117 99 ~157 minecraft:air
fill ~78 100 ~118 ~117 119 ~157 minecraft:air
fill ~78 120 ~118 ~117 139 ~157 minecraft:air
fill ~78 140 ~118 ~117 159 ~157 minecraft:air
fill ~78 160 ~118 ~117 160 ~157 minecraft:air
execute positioned ~78 0 ~118 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~118 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~118 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~118 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~118 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~118 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~118 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~78 0 ~118 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
