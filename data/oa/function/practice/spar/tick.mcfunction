execute store result score @s oa.tmp run data get entity @s Health
# 1.9.276：模擬戦のKO（体力7以下）を倒れた扱いにして、ゆーを持っていればKOの代わりに発動する
execute if score @s oa.tmp matches ..7 if entity @s[tag=!oa.overwork_pending] if function oa:practice/spar/totem run return 0
execute if score @s oa.tmp matches ..7 if entity @s[tag=!oa.overwork_pending] run function oa:practice/spar/ko
