# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-40 0 ~160 ~-1 18 ~200 minecraft:air
fill ~-40 19 ~160 ~-1 37 ~200 minecraft:air
fill ~-40 38 ~160 ~-1 56 ~200 minecraft:air
fill ~-40 57 ~160 ~-1 75 ~200 minecraft:air
fill ~-40 76 ~160 ~-1 94 ~200 minecraft:air
fill ~-40 95 ~160 ~-1 113 ~200 minecraft:air
fill ~-40 114 ~160 ~-1 132 ~200 minecraft:air
fill ~-40 133 ~160 ~-1 151 ~200 minecraft:air
fill ~-40 152 ~160 ~-1 160 ~200 minecraft:air
execute positioned ~-40 0 ~160 run kill @e[tag=br.chest,dx=39,dy=160,dz=40]
execute positioned ~-40 0 ~160 run kill @e[tag=br.ore,dx=39,dy=160,dz=40]
execute positioned ~-40 0 ~160 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=40]
execute positioned ~-40 0 ~160 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=40]
execute positioned ~-40 0 ~160 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=40]
execute positioned ~-40 0 ~160 run kill @e[tag=oa.gim,dx=39,dy=160,dz=40]
execute positioned ~-40 0 ~160 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=40]
execute positioned ~-40 0 ~160 run kill @e[tag=oa.isle,dx=39,dy=160,dz=40]
