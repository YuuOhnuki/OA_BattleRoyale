tag @s remove oa.overwork_active
tag @s add oa.overwork_crash
scoreboard players set @s oa.otime 300
effect give @s minecraft:nausea 15 2 true
effect give @s minecraft:slowness 15 1 true
effect give @s minecraft:poison 10 0 true
playsound minecraft:entity.player.breath player @s ~ ~ ~ 1.4 0.6
