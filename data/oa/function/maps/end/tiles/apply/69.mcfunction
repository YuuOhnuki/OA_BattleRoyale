# 生成: scripts/build_map_end.py（直接編集しない）
execute if score #mode oa.map2 matches 0 run function oa:maps/end/tiles/place/69
execute if score #state oa.map2 matches 2 run return 0
execute positioned ~158 ~-36 ~38 run kill @e[type=minecraft:marker,tag=br.chest,dx=44,dy=80,dz=39]
execute positioned ~158 ~-36 ~38 run kill @e[type=minecraft:marker,tag=br.ore,dx=44,dy=80,dz=39]
scoreboard players set #stage oa.map2 2
scoreboard players set #expectedc oa.map2 1
scoreboard players set #expectedo oa.map2 6
scoreboard players set #localc oa.map2 0
scoreboard players set #localo oa.map2 0
execute positioned ~177 ~3 ~38 if block ~ ~ ~ minecraft:redstone_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_3
execute positioned ~177 ~4 ~40 if block ~ ~ ~ minecraft:redstone_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_3
execute positioned ~191 ~3 ~41 if block ~ ~ ~ minecraft:redstone_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_3
execute positioned ~190 ~3 ~39 if block ~ ~ ~ minecraft:redstone_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_3
execute positioned ~164 ~2 ~74 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute positioned ~166 ~2 ~71 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute positioned ~186 ~3 ~56 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #mode oa.map2 matches 0 positioned ~186 ~3 ~56 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute positioned ~158 ~-36 ~38 run kill @e[type=minecraft:marker,tag=oa.gim,dx=44,dy=80,dz=39]
execute positioned ~158 ~-36 ~38 run kill @e[type=minecraft:block_display,tag=oa.mdeco,dx=44,dy=80,dz=39]
execute positioned ~158 ~-36 ~38 run kill @e[type=minecraft:block_display,tag=oa.isle,dx=44,dy=80,dz=39]
execute unless score #localc oa.map2 matches 1 run return run function oa:map/internal/job/failed
execute unless score #localo oa.map2 matches 6 run return run function oa:map/internal/job/failed
scoreboard players operation #chests oa.map2 += #localc oa.map2
scoreboard players operation #ores oa.map2 += #localo oa.map2
function oa:maps/end/tiles/release/69
scoreboard players add #tile oa.map2 1
execute store result storage oa_map2:args tile int 1 run scoreboard players get #tile oa.map2
execute if score #tile oa.map2 matches 100.. run return run function oa:map/internal/job/finish
schedule function oa:map/internal/job/next 1t replace
