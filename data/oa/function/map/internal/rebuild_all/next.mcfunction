# 1.9.308：全会場の再生成の次の会場へ（キューの先頭を選んで、生成済みなら再生成・未生成なら生成）
execute unless data storage oa:maps rebuild_all.queue[0] run return run function oa:map/internal/rebuild_all/done
data modify storage oa:maps rebuild_all.key set from storage oa:maps rebuild_all.queue[0]
data remove storage oa:maps rebuild_all.queue[0]
function oa:map/internal/rebuild_all/start with storage oa:maps rebuild_all
