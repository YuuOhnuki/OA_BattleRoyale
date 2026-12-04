execute if score #mode oa.map2 matches 0 run function oa:maps/end/tiles/place/84
execute if score #state oa.map2 matches 2 run return 0
execute positioned ~-40 ~-40 ~120 run kill @e[type=minecraft:marker,tag=br.chest,dx=39,dy=80,dz=39]
execute positioned ~-40 ~-40 ~120 run kill @e[type=minecraft:marker,tag=br.ore,dx=39,dy=80,dz=39]
execute positioned ~-40 ~-40 ~120 run kill @e[type=minecraft:marker,tag=oa.gim,dx=39,dy=80,dz=39]
execute positioned ~-40 ~-40 ~120 run kill @e[type=minecraft:block_display,tag=oa.mdeco,dx=39,dy=80,dz=39]
execute positioned ~-40 ~-40 ~120 run kill @e[type=minecraft:end_crystal,tag=oa.mdeco,dx=39,dy=80,dz=39]
scoreboard players set #stage oa.map2 2
scoreboard players set #localc oa.map2 0
scoreboard players set #localo oa.map2 0
scoreboard players set #expectedc oa.map2 0
scoreboard players set #expectedo oa.map2 0
execute if score #sv2 oa.map2 matches 0 run scoreboard players add #expectedc oa.map2 3
execute if score #sv2 oa.map2 matches 0 run scoreboard players add #expectedo oa.map2 2
execute if score #sv2 oa.map2 matches 0 positioned ~-4 ~1 ~129 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 0 positioned ~-13 ~1 ~123 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 0 positioned ~-15 ~2 ~128 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 0 positioned ~-7 ~1 ~127 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 0 positioned ~-12 ~1 ~123 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 0 if score #mode oa.map2 matches 0 positioned ~-15 ~2 ~128 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 0 if score #mode oa.map2 matches 0 positioned ~-7 ~1 ~127 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 0 if score #mode oa.map2 matches 0 positioned ~-12 ~1 ~123 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 0 positioned ~-8 ~19 ~133 align xyz positioned ~0.5 ~0 ~0.5 run summon minecraft:end_crystal ~ ~ ~ {Tags:["oa.mdeco"],Invulnerable:1b,ShowBottom:0b}
execute if score #sv2 oa.map2 matches 1 run scoreboard players add #expectedc oa.map2 3
execute if score #sv2 oa.map2 matches 1 run scoreboard players add #expectedo oa.map2 4
execute if score #sv2 oa.map2 matches 1 positioned ~-5 ~1 ~129 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 1 positioned ~-4 ~1 ~129 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 1 positioned ~-6 ~1 ~129 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 1 positioned ~-5 ~1 ~130 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 1 positioned ~-5 ~1 ~125 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 1 positioned ~-22 ~5 ~122 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 1 positioned ~-1 ~1 ~120 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 1 if score #mode oa.map2 matches 0 positioned ~-5 ~1 ~125 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 1 if score #mode oa.map2 matches 0 positioned ~-22 ~5 ~122 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 1 if score #mode oa.map2 matches 0 positioned ~-1 ~1 ~120 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 1 positioned ~-3 ~7 ~122 align xyz positioned ~0.5 ~0 ~0.5 run summon minecraft:block_display ~ ~ ~ {Tags:["oa.mdeco"],block_state:"minecraft:amethyst_block",view_range:6.0f,Rotation:[0.0f,0.0f],transformation:{translation:[-0.700f,0.000f,-0.700f],left_rotation:[0.2706f,0.0000f,0.2706f,0.9239f],scale:[1.400f,1.400f,1.400f],right_rotation:[0.0f,0.0f,0.0f,1.0f]},brightness:{block:15,sky:15}}
execute if score #sv2 oa.map2 matches 1 positioned ~-3 ~7 ~122 align xyz positioned ~0.5 ~0 ~0.5 run summon minecraft:block_display ~ ~ ~ {Tags:["oa.mdeco"],block_state:"minecraft:end_rod",view_range:6.0f,Rotation:[0.0f,0.0f],transformation:{translation:[-0.150f,-0.840f,-0.150f],left_rotation:[0.0000f,0.0000f,0.0000f,1.0000f],scale:[0.300f,3.080f,0.300f],right_rotation:[0.0f,0.0f,0.0f,1.0f]},brightness:{block:15,sky:15}}
execute if score #sv2 oa.map2 matches 2 run scoreboard players add #expectedc oa.map2 3
execute if score #sv2 oa.map2 matches 2 positioned ~-8 ~1 ~122 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 2 positioned ~-13 ~2 ~129 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 2 positioned ~-2 ~1 ~122 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 2 if score #mode oa.map2 matches 0 positioned ~-8 ~1 ~122 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 2 if score #mode oa.map2 matches 0 positioned ~-13 ~2 ~129 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 2 if score #mode oa.map2 matches 0 positioned ~-2 ~1 ~122 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute unless score #localc oa.map2 = #expectedc oa.map2 run return run function oa:map/internal/job/failed
execute unless score #localo oa.map2 = #expectedo oa.map2 run return run function oa:map/internal/job/failed
scoreboard players operation #chests oa.map2 += #localc oa.map2
scoreboard players operation #ores oa.map2 += #localo oa.map2
function oa:maps/end/tiles/release/84
scoreboard players add #tile oa.map2 1
execute store result storage oa_map2:args tile int 1 run scoreboard players get #tile oa.map2
execute if score #tile oa.map2 matches 100.. run return run function oa:map/internal/job/finish
schedule function oa:map/internal/job/next 1t replace
