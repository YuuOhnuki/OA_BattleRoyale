# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~-160 0 ~160 ~-121 18 ~200 minecraft:air
fill ~-160 19 ~160 ~-121 37 ~200 minecraft:air
fill ~-160 38 ~160 ~-121 56 ~200 minecraft:air
fill ~-160 57 ~160 ~-121 75 ~200 minecraft:air
fill ~-160 76 ~160 ~-121 94 ~200 minecraft:air
fill ~-160 95 ~160 ~-121 113 ~200 minecraft:air
fill ~-160 114 ~160 ~-121 132 ~200 minecraft:air
fill ~-160 133 ~160 ~-121 151 ~200 minecraft:air
fill ~-160 152 ~160 ~-121 160 ~200 minecraft:air
execute positioned ~-160 0 ~160 run kill @e[tag=br.chest,dx=39,dy=160,dz=40]
execute positioned ~-160 0 ~160 run kill @e[tag=br.ore,dx=39,dy=160,dz=40]
execute positioned ~-160 0 ~160 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=40]
execute positioned ~-160 0 ~160 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=40]
execute positioned ~-160 0 ~160 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=40]
execute positioned ~-160 0 ~160 run kill @e[tag=oa.gim,dx=39,dy=160,dz=40]
execute positioned ~-160 0 ~160 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=40]
execute positioned ~-160 0 ~160 run kill @e[tag=oa.isle,dx=39,dy=160,dz=40]
