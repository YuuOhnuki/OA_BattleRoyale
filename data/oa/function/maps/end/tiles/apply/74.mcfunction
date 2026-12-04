execute if score #mode oa.map2 matches 0 run function oa:maps/end/tiles/place/74
execute if score #state oa.map2 matches 2 run return 0
execute positioned ~-40 ~-40 ~80 run kill @e[type=minecraft:marker,tag=br.chest,dx=39,dy=80,dz=39]
execute positioned ~-40 ~-40 ~80 run kill @e[type=minecraft:marker,tag=br.ore,dx=39,dy=80,dz=39]
execute positioned ~-40 ~-40 ~80 run kill @e[type=minecraft:marker,tag=oa.gim,dx=39,dy=80,dz=39]
execute positioned ~-40 ~-40 ~80 run kill @e[type=minecraft:block_display,tag=oa.mdeco,dx=39,dy=80,dz=39]
execute positioned ~-40 ~-40 ~80 run kill @e[type=minecraft:end_crystal,tag=oa.mdeco,dx=39,dy=80,dz=39]
scoreboard players set #stage oa.map2 2
scoreboard players set #localc oa.map2 0
scoreboard players set #localo oa.map2 0
scoreboard players set #expectedc oa.map2 0
scoreboard players set #expectedo oa.map2 0
execute if score #sv2 oa.map2 matches 0 run scoreboard players add #expectedc oa.map2 3
execute if score #sv2 oa.map2 matches 0 run scoreboard players add #expectedo oa.map2 5
execute if score #sv2 oa.map2 matches 0 positioned ~-13 ~1 ~117 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 0 positioned ~-14 ~1 ~118 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 0 positioned ~-15 ~1 ~118 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 0 positioned ~-14 ~1 ~117 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 0 positioned ~-15 ~1 ~119 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 0 positioned ~-6 ~1 ~117 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 0 positioned ~-4 ~1 ~117 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 0 positioned ~-14 ~5 ~104 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 0 if score #mode oa.map2 matches 0 positioned ~-6 ~1 ~117 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 0 if score #mode oa.map2 matches 0 positioned ~-4 ~1 ~117 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 0 if score #mode oa.map2 matches 0 positioned ~-14 ~5 ~104 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 1 run scoreboard players add #expectedc oa.map2 4
execute if score #sv2 oa.map2 matches 1 run scoreboard players add #expectedo oa.map2 2
execute if score #sv2 oa.map2 matches 1 positioned ~-7 ~1 ~105 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 1 positioned ~-12 ~4 ~103 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 1 positioned ~-9 ~1 ~118 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 1 positioned ~-1 ~1 ~118 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 1 positioned ~-21 ~2 ~119 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 1 positioned ~-9 ~1 ~111 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 1 if score #mode oa.map2 matches 0 positioned ~-9 ~1 ~118 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 1 if score #mode oa.map2 matches 0 positioned ~-1 ~1 ~118 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 1 if score #mode oa.map2 matches 0 positioned ~-21 ~2 ~119 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 1 if score #mode oa.map2 matches 0 positioned ~-9 ~1 ~111 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 1 positioned ~-10 ~7 ~115 align xyz positioned ~0.5 ~0 ~0.5 run summon minecraft:block_display ~ ~ ~ {Tags:["oa.mdeco"],block_state:"minecraft:amethyst_block",view_range:6.0f,Rotation:[0.0f,0.0f],transformation:{translation:[-0.700f,0.000f,-0.700f],left_rotation:[0.2706f,0.0000f,0.2706f,0.9239f],scale:[1.400f,1.400f,1.400f],right_rotation:[0.0f,0.0f,0.0f,1.0f]},brightness:{block:15,sky:15}}
execute if score #sv2 oa.map2 matches 1 positioned ~-10 ~7 ~115 align xyz positioned ~0.5 ~0 ~0.5 run summon minecraft:block_display ~ ~ ~ {Tags:["oa.mdeco"],block_state:"minecraft:end_rod",view_range:6.0f,Rotation:[0.0f,0.0f],transformation:{translation:[-0.150f,-0.840f,-0.150f],left_rotation:[0.0000f,0.0000f,0.0000f,1.0000f],scale:[0.300f,3.080f,0.300f],right_rotation:[0.0f,0.0f,0.0f,1.0f]},brightness:{block:15,sky:15}}
execute if score #sv2 oa.map2 matches 2 run scoreboard players add #expectedc oa.map2 3
execute if score #sv2 oa.map2 matches 2 run scoreboard players add #expectedo oa.map2 4
execute if score #sv2 oa.map2 matches 2 positioned ~-16 ~1 ~113 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 2 positioned ~-15 ~1 ~113 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 2 positioned ~-16 ~1 ~112 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 2 positioned ~-15 ~1 ~114 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute if score #sv2 oa.map2 matches 2 positioned ~-6 ~1 ~117 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 2 positioned ~-4 ~1 ~117 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 2 positioned ~-17 ~1 ~115 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest
execute if score #sv2 oa.map2 matches 2 if score #mode oa.map2 matches 0 positioned ~-6 ~1 ~117 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 2 if score #mode oa.map2 matches 0 positioned ~-4 ~1 ~117 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute if score #sv2 oa.map2 matches 2 if score #mode oa.map2 matches 0 positioned ~-17 ~1 ~115 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_basic
execute unless score #localc oa.map2 = #expectedc oa.map2 run return run function oa:map/internal/job/failed
execute unless score #localo oa.map2 = #expectedo oa.map2 run return run function oa:map/internal/job/failed
scoreboard players operation #chests oa.map2 += #localc oa.map2
scoreboard players operation #ores oa.map2 += #localo oa.map2
function oa:maps/end/tiles/release/74
scoreboard players add #tile oa.map2 1
execute store result storage oa_map2:args tile int 1 run scoreboard players get #tile oa.map2
execute if score #tile oa.map2 matches 100.. run return run function oa:map/internal/job/finish
schedule function oa:map/internal/job/next 1t replace
