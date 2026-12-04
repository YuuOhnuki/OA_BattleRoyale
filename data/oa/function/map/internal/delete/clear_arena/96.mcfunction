# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~38 0 ~158 ~77 17 ~202 minecraft:air
fill ~38 18 ~158 ~77 35 ~202 minecraft:air
fill ~38 36 ~158 ~77 53 ~202 minecraft:air
fill ~38 54 ~158 ~77 71 ~202 minecraft:air
fill ~38 72 ~158 ~77 89 ~202 minecraft:air
fill ~38 90 ~158 ~77 107 ~202 minecraft:air
fill ~38 108 ~158 ~77 125 ~202 minecraft:air
fill ~38 126 ~158 ~77 143 ~202 minecraft:air
fill ~38 144 ~158 ~77 160 ~202 minecraft:air
execute positioned ~38 0 ~158 run kill @e[tag=br.chest,dx=39,dy=160,dz=44]
execute positioned ~38 0 ~158 run kill @e[tag=br.ore,dx=39,dy=160,dz=44]
execute positioned ~38 0 ~158 run kill @e[tag=br.matchloot,dx=39,dy=160,dz=44]
execute positioned ~38 0 ~158 run kill @e[tag=br.supply_wait,dx=39,dy=160,dz=44]
execute positioned ~38 0 ~158 run kill @e[tag=br.supply_crate,dx=39,dy=160,dz=44]
execute positioned ~38 0 ~158 run kill @e[tag=oa.gim,dx=39,dy=160,dz=44]
execute positioned ~38 0 ~158 run kill @e[tag=oa.mdeco,dx=39,dy=160,dz=44]
execute positioned ~38 0 ~158 run kill @e[tag=oa.isle,dx=39,dy=160,dz=44]
