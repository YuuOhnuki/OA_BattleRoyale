# 1.9.285：こまめの効果中の命中でCTを1秒短縮（攻撃した人として実行）
scoreboard players remove @s oa.cd 20
execute if score @s oa.cd matches ..-1 run scoreboard players set @s oa.cd 0
scoreboard players add @s oa.k_cut 20
playsound minecraft:block.note_block.pling player @s ~ ~ ~ 0.6 1.8
