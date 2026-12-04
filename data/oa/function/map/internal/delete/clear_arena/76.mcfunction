# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~38 0 ~78 ~77 19 ~117 minecraft:air
fill ~38 20 ~78 ~77 39 ~117 minecraft:air
fill ~38 40 ~78 ~77 59 ~117 minecraft:air
fill ~38 60 ~78 ~77 79 ~117 minecraft:air
fill ~38 80 ~78 ~77 99 ~117 minecraft:air
fill ~38 100 ~78 ~77 119 ~117 minecraft:air
fill ~38 120 ~78 ~77 139 ~117 minecraft:air
fill ~38 140 ~78 ~77 159 ~117 minecraft:air
fill ~38 160 ~78 ~77 160 ~117 minecraft:air
execute positioned ~38 0 ~78 run kill @e[tag=br.chest,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~78 run kill @e[tag=br.ore,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~78 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~78 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~78 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~78 run kill @e[tag=oa.gim,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~78 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=39]
execute positioned ~38 0 ~78 run kill @e[tag=oa.isle,dx=39,dy=160,dz=39]
