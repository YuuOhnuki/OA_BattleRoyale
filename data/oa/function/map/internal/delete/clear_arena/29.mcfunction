# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~160 0 ~-120 ~200 18 ~-81 minecraft:air
fill ~160 19 ~-120 ~200 37 ~-81 minecraft:air
fill ~160 38 ~-120 ~200 56 ~-81 minecraft:air
fill ~160 57 ~-120 ~200 75 ~-81 minecraft:air
fill ~160 76 ~-120 ~200 94 ~-81 minecraft:air
fill ~160 95 ~-120 ~200 113 ~-81 minecraft:air
fill ~160 114 ~-120 ~200 132 ~-81 minecraft:air
fill ~160 133 ~-120 ~200 151 ~-81 minecraft:air
fill ~160 152 ~-120 ~200 160 ~-81 minecraft:air
execute positioned ~160 0 ~-120 run kill @e[tag=br.chest,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-120 run kill @e[tag=br.ore,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-120 run kill @e[tag=br.matchloot,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-120 run kill @e[tag=br.supply_wait,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-120 run kill @e[tag=br.supply_crate,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-120 run kill @e[tag=oa.gim,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-120 run kill @e[tag=oa.mdeco,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-120 run kill @e[tag=oa.isle,dx=40,dy=160,dz=39]
