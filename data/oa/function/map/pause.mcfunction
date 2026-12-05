execute unless score #state oa.map2 matches 1 run return 0
schedule clear oa:map/internal/job/next
schedule clear oa:map/internal/job/wait
# 1.9.308：先に読み込み始めた次の区画のチャンクも解放する
scoreboard players set #rel_all oa.map2 1
execute if data storage oa_map2:job {holding:1b} run function oa:map/internal/job/dispatch_release with storage oa_map2:args
scoreboard players set #rel_all oa.map2 0
scoreboard players set #state oa.map2 2
tellraw @a {text:"[OA Map 400] 停止しました。再開は /function oa:map/resume",color:"yellow"}
