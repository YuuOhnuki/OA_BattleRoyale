execute unless score #active tdm.sys matches 1 run return 0
execute as @a[tag=tdm.player,tag=br.alive] run function oa:tdm/armor/keep
execute if score #warmup tdm.sys matches 1.. run return run function oa:tdm/warmup
scoreboard players add #time tdm.sys 1
execute as @a[tag=tdm.player] run function oa:tdm/count_kills
execute if score #time tdm.sys matches 6000.. run return run function oa:tdm/finish
execute as @a[tag=tdm.player,tag=br.alive,tag=oa.dead] at @s run function oa:tdm/death
scoreboard players remove @a[tag=tdm.player,scores={tdm.wait=1..}] tdm.wait 1
execute as @a[tag=tdm.player,scores={tdm.wait=1..},tag=!oa.dead] at @s run function oa:tdm/wait_tick
execute as @a[tag=tdm.player,tag=!br.alive,scores={tdm.wait=0},tag=!oa.dead] at @s run function oa:tdm/respawn
scoreboard players remove @a[tag=tdm.player,scores={tdm.guard=1..}] tdm.guard 1
execute as @a[tag=tdm.player,tag=br.alive,tag=br.pvp_grace,scores={tdm.guard=0}] run effect clear @s minecraft:resistance
tag @a[tag=tdm.player,tag=br.alive,scores={tdm.guard=0}] remove br.pvp_grace
execute as @a[tag=tdm.player,tag=br.alive] at @s unless dimension oa:tdm run function oa:tdm/death
execute in oa:tdm run function oa:world_tick
execute in oa:tdm run function oa:tdm/loot/tick
execute if score #perf oa.tmp matches 0 run function oa:tdm/hud
execute if score #perf oa.tmp matches 5 as @a[tag=tdm.player,tag=br.alive] run function oa:tdm/hud_player
execute if score #perf oa.tmp matches 10 as @a[tag=tdm.player,tag=br.alive] run function oa:tdm/hud_player
execute if score #perf oa.tmp matches 15 as @a[tag=tdm.player,tag=br.alive] run function oa:tdm/hud_player
