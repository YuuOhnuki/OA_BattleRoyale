# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~38 0 ~-82 ~77 19 ~-43 minecraft:air
fill ~38 20 ~-82 ~77 39 ~-43 minecraft:air
fill ~38 40 ~-82 ~77 59 ~-43 minecraft:air
fill ~38 60 ~-82 ~77 79 ~-43 minecraft:air
fill ~38 80 ~-82 ~77 99 ~-43 minecraft:air
fill ~38 100 ~-82 ~77 119 ~-43 minecraft:air
fill ~38 120 ~-82 ~77 139 ~-43 minecraft:air
fill ~38 140 ~-82 ~77 159 ~-43 minecraft:air
fill ~38 160 ~-82 ~77 160 ~-43 minecraft:air
execute positioned ~38 0 ~-82 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-82 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-82 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-82 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-82 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-82 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-82 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-82 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
