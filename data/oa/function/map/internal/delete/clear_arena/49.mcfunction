# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~160 0 ~-40 ~200 18 ~-1 minecraft:air
fill ~160 19 ~-40 ~200 37 ~-1 minecraft:air
fill ~160 38 ~-40 ~200 56 ~-1 minecraft:air
fill ~160 57 ~-40 ~200 75 ~-1 minecraft:air
fill ~160 76 ~-40 ~200 94 ~-1 minecraft:air
fill ~160 95 ~-40 ~200 113 ~-1 minecraft:air
fill ~160 114 ~-40 ~200 132 ~-1 minecraft:air
fill ~160 133 ~-40 ~200 151 ~-1 minecraft:air
fill ~160 152 ~-40 ~200 160 ~-1 minecraft:air
execute positioned ~160 0 ~-40 run kill @e[tag=br.chest,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-40 run kill @e[tag=br.ore,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-40 run kill @e[tag=br.matchloot,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-40 run kill @e[tag=br.supply_wait,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-40 run kill @e[tag=br.supply_crate,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-40 run kill @e[tag=oa.gim,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-40 run kill @e[tag=oa.mdeco,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-40 run kill @e[tag=oa.isle,dx=40,dy=160,dz=39]
