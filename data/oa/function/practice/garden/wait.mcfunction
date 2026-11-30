# 生成: scripts/gen_practice_garden.py（直接編集しない）
execute in oa:practice unless loaded -50 64 -50 run return run schedule function oa:practice/garden/wait 2t replace
execute in oa:practice unless loaded 49 64 -50 run return run schedule function oa:practice/garden/wait 2t replace
execute in oa:practice unless loaded -50 64 49 run return run schedule function oa:practice/garden/wait 2t replace
execute in oa:practice unless loaded 49 64 49 run return run schedule function oa:practice/garden/wait 2t replace
execute in oa:practice unless loaded 0 64 0 run return run schedule function oa:practice/garden/wait 2t replace
execute in oa:practice positioned 0 64 0 align xyz run function oa:practice/garden/build
data remove storage oa:practice garden_wait
execute in oa:practice run forceload remove -50 -50 49 49
