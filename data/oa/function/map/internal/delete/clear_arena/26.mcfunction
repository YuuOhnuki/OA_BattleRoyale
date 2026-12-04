# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~38 0 ~-122 ~77 19 ~-83 minecraft:air
fill ~38 20 ~-122 ~77 39 ~-83 minecraft:air
fill ~38 40 ~-122 ~77 59 ~-83 minecraft:air
fill ~38 60 ~-122 ~77 79 ~-83 minecraft:air
fill ~38 80 ~-122 ~77 99 ~-83 minecraft:air
fill ~38 100 ~-122 ~77 119 ~-83 minecraft:air
fill ~38 120 ~-122 ~77 139 ~-83 minecraft:air
fill ~38 140 ~-122 ~77 159 ~-83 minecraft:air
fill ~38 160 ~-122 ~77 160 ~-83 minecraft:air
execute positioned ~38 0 ~-122 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-122 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-122 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-122 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-122 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-122 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-122 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-122 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
