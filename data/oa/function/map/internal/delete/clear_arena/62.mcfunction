# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-122 0 ~38 ~-83 19 ~77 minecraft:air
fill ~-122 20 ~38 ~-83 39 ~77 minecraft:air
fill ~-122 40 ~38 ~-83 59 ~77 minecraft:air
fill ~-122 60 ~38 ~-83 79 ~77 minecraft:air
fill ~-122 80 ~38 ~-83 99 ~77 minecraft:air
fill ~-122 100 ~38 ~-83 119 ~77 minecraft:air
fill ~-122 120 ~38 ~-83 139 ~77 minecraft:air
fill ~-122 140 ~38 ~-83 159 ~77 minecraft:air
fill ~-122 160 ~38 ~-83 160 ~77 minecraft:air
execute positioned ~-122 0 ~38 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~38 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~38 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~38 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~38 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~38 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~38 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-122 0 ~38 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
