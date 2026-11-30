# 生成: scripts/gen_practice_garden.py（直接編集しない）
# 入口の移動ボタン：練習ダミーへ
execute unless entity @s[tag=oa.practice] run return 0
execute unless dimension oa:practice run return 0
tp @s 14.5 65 10.5 180 0
playsound minecraft:entity.enderman.teleport player @s ~ ~ ~ 0.6 1.3
