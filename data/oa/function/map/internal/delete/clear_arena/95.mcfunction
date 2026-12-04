# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~0 0 ~160 ~39 18 ~200 minecraft:air
fill ~0 19 ~160 ~39 37 ~200 minecraft:air
fill ~0 38 ~160 ~39 56 ~200 minecraft:air
fill ~0 57 ~160 ~39 75 ~200 minecraft:air
fill ~0 76 ~160 ~39 94 ~200 minecraft:air
fill ~0 95 ~160 ~39 113 ~200 minecraft:air
fill ~0 114 ~160 ~39 132 ~200 minecraft:air
fill ~0 133 ~160 ~39 151 ~200 minecraft:air
fill ~0 152 ~160 ~39 160 ~200 minecraft:air
execute positioned ~0 0 ~160 run kill @e[tag=br.chest,dx=39,dy=160,dz=40]
execute positioned ~0 0 ~160 run kill @e[tag=br.ore,dx=39,dy=160,dz=40]
execute positioned ~0 0 ~160 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=40]
execute positioned ~0 0 ~160 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=40]
execute positioned ~0 0 ~160 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=40]
execute positioned ~0 0 ~160 run kill @e[tag=oa.gim,dx=39,dy=160,dz=40]
execute positioned ~0 0 ~160 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=40]
execute positioned ~0 0 ~160 run kill @e[tag=oa.isle,dx=39,dy=160,dz=40]
