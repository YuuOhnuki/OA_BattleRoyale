# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-2 0 ~38 ~37 19 ~77 minecraft:air
fill ~-2 20 ~38 ~37 39 ~77 minecraft:air
fill ~-2 40 ~38 ~37 59 ~77 minecraft:air
fill ~-2 60 ~38 ~37 79 ~77 minecraft:air
fill ~-2 80 ~38 ~37 99 ~77 minecraft:air
fill ~-2 100 ~38 ~37 119 ~77 minecraft:air
fill ~-2 120 ~38 ~37 139 ~77 minecraft:air
fill ~-2 140 ~38 ~37 159 ~77 minecraft:air
fill ~-2 160 ~38 ~37 160 ~77 minecraft:air
execute positioned ~-2 0 ~38 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~38 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~38 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~38 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~38 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~38 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~38 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-2 0 ~38 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
