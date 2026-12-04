# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-202 0 ~38 ~-163 19 ~77 minecraft:air
fill ~-202 20 ~38 ~-163 39 ~77 minecraft:air
fill ~-202 40 ~38 ~-163 59 ~77 minecraft:air
fill ~-202 60 ~38 ~-163 79 ~77 minecraft:air
fill ~-202 80 ~38 ~-163 99 ~77 minecraft:air
fill ~-202 100 ~38 ~-163 119 ~77 minecraft:air
fill ~-202 120 ~38 ~-163 139 ~77 minecraft:air
fill ~-202 140 ~38 ~-163 159 ~77 minecraft:air
fill ~-202 160 ~38 ~-163 160 ~77 minecraft:air
execute positioned ~-202 0 ~38 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~38 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~38 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~38 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~38 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~38 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~38 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~-202 0 ~38 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
