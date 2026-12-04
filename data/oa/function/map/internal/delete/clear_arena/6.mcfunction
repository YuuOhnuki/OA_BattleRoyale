# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~38 0 ~-202 ~77 19 ~-163 minecraft:air
fill ~38 20 ~-202 ~77 39 ~-163 minecraft:air
fill ~38 40 ~-202 ~77 59 ~-163 minecraft:air
fill ~38 60 ~-202 ~77 79 ~-163 minecraft:air
fill ~38 80 ~-202 ~77 99 ~-163 minecraft:air
fill ~38 100 ~-202 ~77 119 ~-163 minecraft:air
fill ~38 120 ~-202 ~77 139 ~-163 minecraft:air
fill ~38 140 ~-202 ~77 159 ~-163 minecraft:air
fill ~38 160 ~-202 ~77 160 ~-163 minecraft:air
execute positioned ~38 0 ~-202 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-202 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-202 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-202 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-202 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-202 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-202 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~-202 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
