# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~38 0 ~-2 ~77 19 ~37 minecraft:air
fill ~38 20 ~-2 ~77 39 ~37 minecraft:air
fill ~38 40 ~-2 ~77 59 ~37 minecraft:air
fill ~38 60 ~-2 ~77 79 ~37 minecraft:air
fill ~38 80 ~-2 ~77 99 ~37 minecraft:air
fill ~38 100 ~-2 ~77 119 ~37 minecraft:air
fill ~38 120 ~-2 ~77 139 ~37 minecraft:air
fill ~38 140 ~-2 ~77 159 ~37 minecraft:air
fill ~38 160 ~-2 ~77 160 ~37 minecraft:air
execute positioned ~38 0 ~-2 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-2 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-2 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-2 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-2 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-2 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-2 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-2 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
