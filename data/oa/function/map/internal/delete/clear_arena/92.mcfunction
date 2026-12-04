# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-120 0 ~160 ~-81 18 ~200 minecraft:air
fill ~-120 19 ~160 ~-81 37 ~200 minecraft:air
fill ~-120 38 ~160 ~-81 56 ~200 minecraft:air
fill ~-120 57 ~160 ~-81 75 ~200 minecraft:air
fill ~-120 76 ~160 ~-81 94 ~200 minecraft:air
fill ~-120 95 ~160 ~-81 113 ~200 minecraft:air
fill ~-120 114 ~160 ~-81 132 ~200 minecraft:air
fill ~-120 133 ~160 ~-81 151 ~200 minecraft:air
fill ~-120 152 ~160 ~-81 160 ~200 minecraft:air
execute positioned ~-120 0 ~160 run kill @e[tag=br.chest,dx=39,dy=160,dz=40]
execute positioned ~-120 0 ~160 run kill @e[tag=br.ore,dx=39,dy=160,dz=40]
execute positioned ~-120 0 ~160 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=40]
execute positioned ~-120 0 ~160 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=40]
execute positioned ~-120 0 ~160 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=40]
execute positioned ~-120 0 ~160 run kill @e[tag=oa.gim,dx=39,dy=160,dz=40]
execute positioned ~-120 0 ~160 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=40]
execute positioned ~-120 0 ~160 run kill @e[tag=oa.isle,dx=39,dy=160,dz=40]
