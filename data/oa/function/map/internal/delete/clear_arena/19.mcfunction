# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~160 0 ~-160 ~200 18 ~-121 minecraft:air
fill ~160 19 ~-160 ~200 37 ~-121 minecraft:air
fill ~160 38 ~-160 ~200 56 ~-121 minecraft:air
fill ~160 57 ~-160 ~200 75 ~-121 minecraft:air
fill ~160 76 ~-160 ~200 94 ~-121 minecraft:air
fill ~160 95 ~-160 ~200 113 ~-121 minecraft:air
fill ~160 114 ~-160 ~200 132 ~-121 minecraft:air
fill ~160 133 ~-160 ~200 151 ~-121 minecraft:air
fill ~160 152 ~-160 ~200 160 ~-121 minecraft:air
execute positioned ~160 0 ~-160 run kill @e[tag=br.chest,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-160 run kill @e[tag=br.ore,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-160 run kill @e[tag=br.matchloot,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-160 run kill @e[tag=br.supply_wait,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-160 run kill @e[tag=br.supply_crate,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-160 run kill @e[tag=oa.gim,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-160 run kill @e[tag=oa.mdeco,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~-160 run kill @e[tag=oa.isle,dx=40,dy=160,dz=39]
