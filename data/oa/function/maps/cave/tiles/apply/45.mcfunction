# 生成: scripts/build_map_cave.py（直接編集しない）
execute if score #mode oa.map2 matches 0 run function oa:maps/cave/tiles/place/45
execute if score #state oa.map2 matches 2 run return 0
execute positioned ~-2 ~-40 ~-42 run kill @e[type=minecraft:marker,tag=br.chest,dx=39,dy=40,dz=39]
execute positioned ~-2 ~-40 ~-42 run kill @e[type=minecraft:marker,tag=br.ore,dx=39,dy=40,dz=39]
scoreboard players set #stage oa.map2 2
scoreboard players set #expectedc oa.map2 1
scoreboard players set #expectedo oa.map2 39
scoreboard players set #localc oa.map2 0
scoreboard players set #localo oa.map2 0
execute positioned ~35 ~-30 ~-33 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute positioned ~36 ~-30 ~-31 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute positioned ~18 ~-29 ~-33 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~17 ~-29 ~-33 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~18 ~-28 ~-33 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~18 ~-27 ~-33 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~17 ~-28 ~-33 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~17 ~-26 ~-33 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~28 ~-27 ~-23 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~28 ~-28 ~-24 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~28 ~-29 ~-23 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~28 ~-26 ~-24 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~28 ~-25 ~-23 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~28 ~-29 ~-24 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~12 ~-29 ~-36 if block ~ ~ ~ minecraft:deepslate_redstone_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_4
execute positioned ~12 ~-29 ~-37 if block ~ ~ ~ minecraft:deepslate_redstone_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_4
execute positioned ~12 ~-28 ~-37 if block ~ ~ ~ minecraft:deepslate_redstone_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_4
execute positioned ~12 ~-27 ~-36 if block ~ ~ ~ minecraft:deepslate_redstone_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_4
execute positioned ~12 ~-27 ~-38 if block ~ ~ ~ minecraft:deepslate_redstone_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_4
execute positioned ~12 ~-28 ~-35 if block ~ ~ ~ minecraft:deepslate_redstone_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_4
execute positioned ~-2 ~-28 ~-37 if block ~ ~ ~ minecraft:deepslate_redstone_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_4
execute positioned ~25 ~-29 ~-28 if block ~ ~ ~ minecraft:deepslate_redstone_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_4
execute positioned ~25 ~-28 ~-28 if block ~ ~ ~ minecraft:deepslate_redstone_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_4
execute positioned ~25 ~-29 ~-27 if block ~ ~ ~ minecraft:deepslate_redstone_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_4
execute positioned ~25 ~-28 ~-27 if block ~ ~ ~ minecraft:deepslate_redstone_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_4
execute positioned ~25 ~-27 ~-28 if block ~ ~ ~ minecraft:deepslate_redstone_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_4
execute positioned ~37 ~-28 ~-7 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~36 ~-29 ~-7 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~37 ~-30 ~-7 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~33 ~-29 ~-15 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~33 ~-28 ~-16 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~33 ~-27 ~-16 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~33 ~-30 ~-15 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~33 ~-27 ~-15 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~27 ~-27 ~-34 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~27 ~-28 ~-34 if block ~ ~ ~ minecraft:deepslate_coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_2
execute positioned ~27 ~-26 ~-34 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute positioned ~26 ~-25 ~-34 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute positioned ~27 ~-25 ~-35 if block ~ ~ ~ minecraft:coal_ore align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/ore_1
execute positioned ~0 ~-29 ~-18 if block ~ ~ ~ minecraft:chest align xyz positioned ~0.5 ~0.5 ~0.5 summon minecraft:marker run function oa:map/internal/register/chest_rich
execute if score #mode oa.map2 matches 0 positioned ~0 ~-29 ~-18 if block ~ ~ ~ minecraft:chest run loot replace block ~ ~ ~ container.0 27 loot oa:br/chest_site
execute unless score #localc oa.map2 matches 1 run return run function oa:map/internal/job/failed
execute unless score #localo oa.map2 matches 39 run return run function oa:map/internal/job/failed
scoreboard players operation #chests oa.map2 += #localc oa.map2
scoreboard players operation #ores oa.map2 += #localo oa.map2
function oa:maps/cave/tiles/release/45
scoreboard players add #tile oa.map2 1
execute store result storage oa_map2:args tile int 1 run scoreboard players get #tile oa.map2
execute if score #tile oa.map2 matches 100.. run return run function oa:map/internal/job/finish
schedule function oa:map/internal/job/next 1t replace
