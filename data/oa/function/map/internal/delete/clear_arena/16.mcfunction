# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~38 0 ~-162 ~77 19 ~-123 minecraft:air
fill ~38 20 ~-162 ~77 39 ~-123 minecraft:air
fill ~38 40 ~-162 ~77 59 ~-123 minecraft:air
fill ~38 60 ~-162 ~77 79 ~-123 minecraft:air
fill ~38 80 ~-162 ~77 99 ~-123 minecraft:air
fill ~38 100 ~-162 ~77 119 ~-123 minecraft:air
fill ~38 120 ~-162 ~77 139 ~-123 minecraft:air
fill ~38 140 ~-162 ~77 159 ~-123 minecraft:air
fill ~38 160 ~-162 ~77 160 ~-123 minecraft:air
execute positioned ~38 0 ~-162 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-162 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-162 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-162 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-162 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-162 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-162 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-162 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
