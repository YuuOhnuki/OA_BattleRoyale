schedule clear oa:map/internal/job/next
schedule clear oa:map/internal/job/wait
# 1.9.308：先に読み込み始めた次の区画のチャンクも解放する
scoreboard players set #rel_all oa.map2 1
execute if data storage oa_map2:job {holding:1b} run function oa:map/internal/job/dispatch_release with storage oa_map2:args
scoreboard players set #rel_all oa.map2 0
data modify storage oa_map2:job working set value 0b
