# 1.9.308：今の会場の生成（または保存からの復元）が終わるまで2秒ごとに待つ。試合が始まって生成が一時停止している間も待つ
execute unless data storage oa:maps rebuild_all.queue run return 0
execute if data storage oa_map2:job {working:1b} run return run schedule function oa:map/internal/rebuild_all/wait 40t replace
execute if score #busy oa.template matches 1 run return run schedule function oa:map/internal/rebuild_all/wait 40t replace
execute store result score #ra_done oa.tmp run data get storage oa:maps rebuild_all.done
scoreboard players add #ra_done oa.tmp 1
execute store result storage oa:maps rebuild_all.done int 1 run scoreboard players get #ra_done oa.tmp
tellraw @a [{text:"[会場の生成] ",color:"gold"},{text:"全会場の再生成 ",color:"gold"},{score:{name:"#ra_done",objective:"oa.tmp"},color:"white"},{text:"/5",color:"gray"}]
function oa:map/internal/rebuild_all/next
