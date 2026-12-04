# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-200 0 ~160 ~-161 18 ~200 minecraft:air
fill ~-200 19 ~160 ~-161 37 ~200 minecraft:air
fill ~-200 38 ~160 ~-161 56 ~200 minecraft:air
fill ~-200 57 ~160 ~-161 75 ~200 minecraft:air
fill ~-200 76 ~160 ~-161 94 ~200 minecraft:air
fill ~-200 95 ~160 ~-161 113 ~200 minecraft:air
fill ~-200 114 ~160 ~-161 132 ~200 minecraft:air
fill ~-200 133 ~160 ~-161 151 ~200 minecraft:air
fill ~-200 152 ~160 ~-161 160 ~200 minecraft:air
execute positioned ~-200 0 ~160 run kill @e[tag=br.chest,dx=39,dy=160,dz=40]
execute positioned ~-200 0 ~160 run kill @e[tag=br.ore,dx=39,dy=160,dz=40]
execute positioned ~-200 0 ~160 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=40]
execute positioned ~-200 0 ~160 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=40]
execute positioned ~-200 0 ~160 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=40]
execute positioned ~-200 0 ~160 run kill @e[tag=oa.gim,dx=39,dy=160,dz=40]
execute positioned ~-200 0 ~160 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=40]
execute positioned ~-200 0 ~160 run kill @e[tag=oa.isle,dx=39,dy=160,dz=40]
