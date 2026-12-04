# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~38 0 ~-42 ~77 19 ~-3 minecraft:air
fill ~38 20 ~-42 ~77 39 ~-3 minecraft:air
fill ~38 40 ~-42 ~77 59 ~-3 minecraft:air
fill ~38 60 ~-42 ~77 79 ~-3 minecraft:air
fill ~38 80 ~-42 ~77 99 ~-3 minecraft:air
fill ~38 100 ~-42 ~77 119 ~-3 minecraft:air
fill ~38 120 ~-42 ~77 139 ~-3 minecraft:air
fill ~38 140 ~-42 ~77 159 ~-3 minecraft:air
fill ~38 160 ~-42 ~77 160 ~-3 minecraft:air
execute positioned ~38 0 ~-42 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-42 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-42 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-42 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-42 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-42 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-42 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-42 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
