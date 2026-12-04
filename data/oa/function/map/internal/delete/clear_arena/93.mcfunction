# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-80 0 ~160 ~-41 18 ~200 minecraft:air
fill ~-80 19 ~160 ~-41 37 ~200 minecraft:air
fill ~-80 38 ~160 ~-41 56 ~200 minecraft:air
fill ~-80 57 ~160 ~-41 75 ~200 minecraft:air
fill ~-80 76 ~160 ~-41 94 ~200 minecraft:air
fill ~-80 95 ~160 ~-41 113 ~200 minecraft:air
fill ~-80 114 ~160 ~-41 132 ~200 minecraft:air
fill ~-80 133 ~160 ~-41 151 ~200 minecraft:air
fill ~-80 152 ~160 ~-41 160 ~200 minecraft:air
execute positioned ~-80 0 ~160 run kill @e[tag=br.chest,dx=39,dy=160,dz=40]
execute positioned ~-80 0 ~160 run kill @e[tag=br.ore,dx=39,dy=160,dz=40]
execute positioned ~-80 0 ~160 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=40]
execute positioned ~-80 0 ~160 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=40]
execute positioned ~-80 0 ~160 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=40]
execute positioned ~-80 0 ~160 run kill @e[tag=oa.gim,dx=39,dy=160,dz=40]
execute positioned ~-80 0 ~160 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=40]
execute positioned ~-80 0 ~160 run kill @e[tag=oa.isle,dx=39,dy=160,dz=40]
