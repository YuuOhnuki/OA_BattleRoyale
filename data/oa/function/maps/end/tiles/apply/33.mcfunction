execute if score #mode oa.map2 matches 0 run function oa:maps/end/tiles/place/33
execute if score #state oa.map2 matches 2 run return 0
execute positioned ~-80 ~-40 ~-80 run kill @e[type=minecraft:marker,tag=br.chest,dx=39,dy=80,dz=39]
execute positioned ~-80 ~-40 ~-80 run kill @e[type=minecraft:marker,tag=br.ore,dx=39,dy=80,dz=39]
execute positioned ~-80 ~-40 ~-80 run kill @e[type=minecraft:marker,tag=oa.gim,dx=39,dy=80,dz=39]
execute positioned ~-80 ~-40 ~-80 run kill @e[type=minecraft:block_display,tag=oa.mdeco,dx=39,dy=80,dz=39]
execute positioned ~-80 ~-40 ~-80 run kill @e[type=minecraft:end_crystal,tag=oa.mdeco,dx=39,dy=80,dz=39]
scoreboard players set #stage oa.map2 2
scoreboard players set #localc oa.map2 0
scoreboard players set #localo oa.map2 0
scoreboard players set #expectedc oa.map2 0
scoreboard players set #expectedo oa.map2 0
execute positioned ~-80 ~1 ~-79 align xyz positioned ~0.5 ~0 ~0.5 run summon minecraft:marker ~ ~ ~ {Tags:["oa.gim","oa.gim_grav","oa.gim_grav_28"]}
execute if score #sv5 oa.map2 matches 0 run scoreboard players add #expectedc oa.map2 3
execute if score #sv5 oa.map2 matches 0 run scoreboard players add #expectedo oa.map2 1
execute if score #sv5 oa.map2 matches 0 positioned ~-68 ~1 ~-72 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv5 oa.map2 matches 0 positioned ~-79 ~15 ~-78 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv5 oa.map2 matches 0 positioned ~-79 ~1 ~-78 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv5 oa.map2 matches 0 positioned ~-76 ~1 ~-69 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv5 oa.map2 matches 0 if score #mode oa.map2 matches 0 positioned ~-79 ~15 ~-78 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv5 oa.map2 matches 0 if score #mode oa.map2 matches 0 positioned ~-79 ~1 ~-78 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv5 oa.map2 matches 0 if score #mode oa.map2 matches 0 positioned ~-76 ~1 ~-69 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv5 oa.map2 matches 1 run scoreboard players add #expectedc oa.map2 3
execute if score #sv5 oa.map2 matches 1 run scoreboard players add #expectedo oa.map2 3
execute if score #sv5 oa.map2 matches 1 positioned ~-75 ~1 ~-70 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv5 oa.map2 matches 1 positioned ~-65 ~3 ~-79 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv5 oa.map2 matches 1 positioned ~-73 ~1 ~-79 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv5 oa.map2 matches 1 positioned ~-76 ~1 ~-79 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv5 oa.map2 matches 1 positioned ~-66 ~2 ~-80 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv5 oa.map2 matches 1 positioned ~-79 ~1 ~-67 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv5 oa.map2 matches 1 if score #mode oa.map2 matches 0 positioned ~-76 ~1 ~-79 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv5 oa.map2 matches 1 if score #mode oa.map2 matches 0 positioned ~-66 ~2 ~-80 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv5 oa.map2 matches 1 if score #mode oa.map2 matches 0 positioned ~-79 ~1 ~-67 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv5 oa.map2 matches 2 run scoreboard players add #expectedc oa.map2 2
execute if score #sv5 oa.map2 matches 2 run scoreboard players add #expectedo oa.map2 1
execute if score #sv5 oa.map2 matches 2 positioned ~-74 ~1 ~-76 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv5 oa.map2 matches 2 positioned ~-79 ~1 ~-80 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv5 oa.map2 matches 2 positioned ~-69 ~1 ~-76 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv5 oa.map2 matches 2 if score #mode oa.map2 matches 0 positioned ~-79 ~1 ~-80 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv5 oa.map2 matches 2 if score #mode oa.map2 matches 0 positioned ~-69 ~1 ~-76 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute unless score #localc oa.map2 = #expectedc oa.map2 run return run function oa:map/internal/job/failed
execute unless score #localo oa.map2 = #expectedo oa.map2 run return run function oa:map/internal/job/failed
scoreboard players operation #chests oa.map2 += #localc oa.map2
scoreboard players operation #ores oa.map2 += #localo oa.map2
function oa:maps/end/tiles/release/33
scoreboard players add #tile oa.map2 1
execute store result storage oa_map2:args tile int 1 run scoreboard players get #tile oa.map2
execute if score #tile oa.map2 matches 100.. run return run function oa:map/internal/job/finish
schedule function oa:map/internal/job/next 1t replace
