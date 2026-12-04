# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~160 0 ~0 ~200 18 ~39 minecraft:air
fill ~160 19 ~0 ~200 37 ~39 minecraft:air
fill ~160 38 ~0 ~200 56 ~39 minecraft:air
fill ~160 57 ~0 ~200 75 ~39 minecraft:air
fill ~160 76 ~0 ~200 94 ~39 minecraft:air
fill ~160 95 ~0 ~200 113 ~39 minecraft:air
fill ~160 114 ~0 ~200 132 ~39 minecraft:air
fill ~160 133 ~0 ~200 151 ~39 minecraft:air
fill ~160 152 ~0 ~200 160 ~39 minecraft:air
execute positioned ~160 0 ~0 run kill @e[tag=br.chest,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~0 run kill @e[tag=br.ore,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~0 run kill @e[tag=br.matchloot,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~0 run kill @e[tag=br.supply_wait,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~0 run kill @e[tag=br.supply_crate,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~0 run kill @e[tag=oa.gim,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~0 run kill @e[tag=oa.mdeco,dx=40,dy=160,dz=39]
execute positioned ~160 0 ~0 run kill @e[tag=oa.isle,dx=40,dy=160,dz=39]
