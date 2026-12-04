execute if score #mode oa.map2 matches 0 run function oa:maps/end/tiles/place/24
execute if score #state oa.map2 matches 2 run return 0
execute positioned ~-40 ~-40 ~-120 run kill @e[type=minecraft:marker,tag=br.chest,dx=39,dy=80,dz=39]
execute positioned ~-40 ~-40 ~-120 run kill @e[type=minecraft:marker,tag=br.ore,dx=39,dy=80,dz=39]
execute positioned ~-40 ~-40 ~-120 run kill @e[type=minecraft:marker,tag=oa.gim,dx=39,dy=80,dz=39]
execute positioned ~-40 ~-40 ~-120 run kill @e[type=minecraft:block_display,tag=oa.mdeco,dx=39,dy=80,dz=39]
execute positioned ~-40 ~-40 ~-120 run kill @e[type=minecraft:end_crystal,tag=oa.mdeco,dx=39,dy=80,dz=39]
scoreboard players set #stage oa.map2 2
scoreboard players set #localc oa.map2 0
scoreboard players set #localo oa.map2 0
scoreboard players set #expectedc oa.map2 0
scoreboard players set #expectedo oa.map2 0
execute positioned ~-12 ~1 ~-103 align xyz positioned ~0.5 ~0 ~0.5 run summon minecraft:marker ~ ~ ~ {Tags:["oa.gim","oa.gim_tp","oa.gim_tp_23_0_211"]}
execute if score #sv6 oa.map2 matches 0 run scoreboard players add #expectedc oa.map2 2
execute if score #sv6 oa.map2 matches 0 positioned ~-1 ~1 ~-104 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv6 oa.map2 matches 0 positioned ~-8 ~1 ~-108 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv6 oa.map2 matches 0 if score #mode oa.map2 matches 0 positioned ~-1 ~1 ~-104 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv6 oa.map2 matches 0 if score #mode oa.map2 matches 0 positioned ~-8 ~1 ~-108 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv6 oa.map2 matches 1 run scoreboard players add #expectedc oa.map2 1
execute if score #sv6 oa.map2 matches 1 run scoreboard players add #expectedo oa.map2 6
execute if score #sv6 oa.map2 matches 1 positioned ~-7 ~1 ~-110 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv6 oa.map2 matches 1 positioned ~-3 ~1 ~-111 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv6 oa.map2 matches 1 positioned ~-4 ~1 ~-107 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv6 oa.map2 matches 1 positioned ~-3 ~1 ~-107 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv6 oa.map2 matches 1 positioned ~-5 ~1 ~-107 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv6 oa.map2 matches 1 positioned ~-4 ~1 ~-106 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv6 oa.map2 matches 1 positioned ~-4 ~2 ~-102 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv6 oa.map2 matches 1 if score #mode oa.map2 matches 0 positioned ~-4 ~2 ~-102 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv6 oa.map2 matches 2 run scoreboard players add #expectedc oa.map2 4
execute if score #sv6 oa.map2 matches 2 run scoreboard players add #expectedo oa.map2 1
execute if score #sv6 oa.map2 matches 2 positioned ~-2 ~1 ~-117 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv6 oa.map2 matches 2 positioned ~-1 ~1 ~-113 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv6 oa.map2 matches 2 positioned ~-11 ~2 ~-114 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv6 oa.map2 matches 2 positioned ~-7 ~1 ~-106 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv6 oa.map2 matches 2 positioned ~-3 ~1 ~-115 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv6 oa.map2 matches 2 if score #mode oa.map2 matches 0 positioned ~-1 ~1 ~-113 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv6 oa.map2 matches 2 if score #mode oa.map2 matches 0 positioned ~-11 ~2 ~-114 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv6 oa.map2 matches 2 if score #mode oa.map2 matches 0 positioned ~-7 ~1 ~-106 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv6 oa.map2 matches 2 if score #mode oa.map2 matches 0 positioned ~-3 ~1 ~-115 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute unless score #localc oa.map2 = #expectedc oa.map2 run return run function oa:map/internal/job/failed
execute unless score #localo oa.map2 = #expectedo oa.map2 run return run function oa:map/internal/job/failed
scoreboard players operation #chests oa.map2 += #localc oa.map2
scoreboard players operation #ores oa.map2 += #localo oa.map2
function oa:maps/end/tiles/release/24
scoreboard players add #tile oa.map2 1
execute store result storage oa_map2:args tile int 1 run scoreboard players get #tile oa.map2
execute if score #tile oa.map2 matches 100.. run return run function oa:map/internal/job/finish
schedule function oa:map/internal/job/next 1t replace
