# 1.9.308：全会場の再生成の終わり。元のマップの選択に戻す
data modify storage oa:maps rebuild_all.queue set value []
function oa:map/internal/rebuild_all/back with storage oa:maps rebuild_all
data remove storage oa:maps rebuild_all
tellraw @a [{text:"[会場の生成] ",color:"gold"},{text:"全会場の再生成が終わりました",color:"green"}]
