# 生成: scripts/gen_practice_garden.py（直接編集しない）
# 入口の移動ボタン：吹き飛ぶ標的へ
execute unless entity @s[tag=oa.practice] run return 0
execute unless dimension oa:practice run return 0
tp @s 20.5 65 -28.5 180 0
playsound minecraft:entity.enderman.teleport player @s ~ ~ ~ 0.6 1.3
