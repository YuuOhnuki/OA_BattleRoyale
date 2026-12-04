# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~160 0 ~-200 ~200 18 ~-161 minecraft:air
fill ~160 19 ~-200 ~200 37 ~-161 minecraft:air
fill ~160 38 ~-200 ~200 56 ~-161 minecraft:air
fill ~160 57 ~-200 ~200 75 ~-161 minecraft:air
fill ~160 76 ~-200 ~200 94 ~-161 minecraft:air
fill ~160 95 ~-200 ~200 113 ~-161 minecraft:air
fill ~160 114 ~-200 ~200 132 ~-161 minecraft:air
fill ~160 133 ~-200 ~200 151 ~-161 minecraft:air
fill ~160 152 ~-200 ~200 160 ~-161 minecraft:air
execute positioned ~160 0 ~-200 run kill @e[tag=br.chest,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-200 run kill @e[tag=br.ore,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-200 run kill @e[tag=br.matchloot,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-200 run kill @e[tag=br.supply_wait,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-200 run kill @e[tag=br.supply_crate,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-200 run kill @e[tag=oa.gim,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-200 run kill @e[tag=oa.mdeco,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-200 run kill @e[tag=oa.isle,dx=40,dy=160,dz=39]
