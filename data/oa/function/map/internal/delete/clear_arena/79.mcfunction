# 生成: scripts/mapkit.py（直接編集しない）。BR専用ディメンションの生成範囲 Y=0..160。各 fill は32768ブロック以下。
fill ~158 0 ~78 ~202 17 ~117 minecraft:air
fill ~158 18 ~78 ~202 35 ~117 minecraft:air
fill ~158 36 ~78 ~202 53 ~117 minecraft:air
fill ~158 54 ~78 ~202 71 ~117 minecraft:air
fill ~158 72 ~78 ~202 89 ~117 minecraft:air
fill ~158 90 ~78 ~202 107 ~117 minecraft:air
fill ~158 108 ~78 ~202 125 ~117 minecraft:air
fill ~158 126 ~78 ~202 143 ~117 minecraft:air
fill ~158 144 ~78 ~202 160 ~117 minecraft:air
execute positioned ~158 0 ~78 run kill @e[tag=br.chest,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~78 run kill @e[tag=br.ore,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~78 run kill @e[tag=br.matchloot,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~78 run kill @e[tag=br.supply_wait,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~78 run kill @e[tag=br.supply_crate,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~78 run kill @e[tag=oa.gim,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~78 run kill @e[tag=oa.mdeco,dx=44,dy=160,dz=39]
execute positioned ~158 0 ~78 run kill @e[tag=oa.isle,dx=44,dy=160,dz=39]
