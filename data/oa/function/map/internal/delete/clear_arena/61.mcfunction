# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-162 0 ~38 ~-123 19 ~77 minecraft:air
fill ~-162 20 ~38 ~-123 39 ~77 minecraft:air
fill ~-162 40 ~38 ~-123 59 ~77 minecraft:air
fill ~-162 60 ~38 ~-123 79 ~77 minecraft:air
fill ~-162 80 ~38 ~-123 99 ~77 minecraft:air
fill ~-162 100 ~38 ~-123 119 ~77 minecraft:air
fill ~-162 120 ~38 ~-123 139 ~77 minecraft:air
fill ~-162 140 ~38 ~-123 159 ~77 minecraft:air
fill ~-162 160 ~38 ~-123 160 ~77 minecraft:air
execute positioned ~-162 0 ~38 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~38 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~38 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~38 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~38 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~38 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~38 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-162 0 ~38 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
