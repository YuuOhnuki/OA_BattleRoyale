# 1.9.276：模擬戦のKOの代わりにゆー（オーバーワーク）を発動する。持っていなければ 0 を返す（KOへ進む）。
# 以前は致死ダメージでしか発動しないため、KO（体力7以下）が先に来て、トーテムが残ったままKO→あとから効果だけ残る、などが起きていた
execute unless items entity @s container.* *[minecraft:custom_data~{oa_overwork:1b}] unless items entity @s weapon.offhand *[minecraft:custom_data~{oa_overwork:1b}] run return 0
scoreboard players set #spar_off oa.tmp 0
execute if items entity @s weapon.offhand *[minecraft:custom_data~{oa_overwork:1b}] run scoreboard players set #spar_off oa.tmp 1
execute if score #spar_off oa.tmp matches 1 run item replace entity @s weapon.offhand with minecraft:air
execute if score #spar_off oa.tmp matches 0 run clear @s *[minecraft:custom_data~{oa_overwork:1b}] 1
# バニラのトーテムと同じ効果（体力の回復はKOの線より上へ）
effect clear @s minecraft:poison
effect give @s minecraft:instant_health 1 1 true
effect give @s minecraft:regeneration 45 1 true
effect give @s minecraft:absorption 5 1 true
effect give @s minecraft:fire_resistance 40 0 true
particle minecraft:totem_of_undying ~ ~1 ~ 0.6 0.9 0.6 0.5 120 normal @a[distance=..32]
scoreboard players set @s oa.owait 2
tag @s add oa.overwork_pending
tag @s add oa.overwork_native
execute if entity @s[tag=oa.db_infinite,gamemode=!creative] run function oa:give/overwork
return 1
