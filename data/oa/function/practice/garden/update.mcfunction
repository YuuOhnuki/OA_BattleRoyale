# 生成: scripts/gen_practice_garden.py（直接編集しない）
# 練習場に人がいて、仕上げの版が違うとき（practice/tick から）。範囲を読み込んでから置く
execute if data storage oa:practice {building:1b} run return 0
execute if data storage oa:practice {garden_wait:1b} run return 0
data modify storage oa:practice garden_wait set value 1b
execute in oa:practice run forceload add -50 -50 49 49
schedule function oa:practice/garden/wait 2t replace
