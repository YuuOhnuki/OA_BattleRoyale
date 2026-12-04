# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~38 0 ~118 ~77 19 ~157 minecraft:air
fill ~38 20 ~118 ~77 39 ~157 minecraft:air
fill ~38 40 ~118 ~77 59 ~157 minecraft:air
fill ~38 60 ~118 ~77 79 ~157 minecraft:air
fill ~38 80 ~118 ~77 99 ~157 minecraft:air
fill ~38 100 ~118 ~77 119 ~157 minecraft:air
fill ~38 120 ~118 ~77 139 ~157 minecraft:air
fill ~38 140 ~118 ~77 159 ~157 minecraft:air
fill ~38 160 ~118 ~77 160 ~157 minecraft:air
execute positioned ~38 0 ~118 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~118 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~118 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~118 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~118 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~118 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~118 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~118 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
