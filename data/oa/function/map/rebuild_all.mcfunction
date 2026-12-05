# 1.9.308：5つの会場（地上→ネザー→地下→天空島→エンド）を順に作り直す（未生成の会場は生成）。終わると元のマップの選択に戻す。
# 使い方：/function oa:map/rebuild_all（管理者・試合停止中）。管理コード 18。手作業の編集を保存した会場は、その保存から復元する（各会場の再生成と同じ）
execute if entity @s[type=minecraft:player] unless entity @s[tag=br.admin] unless entity @s[tag=br.host] run return run tellraw @s {text:"登録済み管理者のみ実行できます。",color:"red"}
execute if score #editing oa.template matches 1 run return run tellraw @s {text:"会場の手編集中です。/oaplugin map end で編集を終了してください",color:"yellow"}
execute if score #busy oa.template matches 1 run return run tellraw @s {text:"マップの保存／復元が処理中です。完了までお待ちください。",color:"yellow"}
execute if data storage oa_map2:job {working:1b} run return run tellraw @s {text:"マップ生成・削除の処理を先に完了してください。",color:"yellow"}
execute unless score #state br.state matches 0 run return run tellraw @s {text:"試合停止中に実行してください。",color:"red"}
execute if data storage oa:maps rebuild_all.queue[0] run return run tellraw @s {text:"全会場の再生成はすでに進行中です。",color:"yellow"}
data modify storage oa:maps rebuild_all set value {queue:["br","nether","cave","sky","end"],done:0}
data modify storage oa:maps rebuild_all.back set from storage oa:maps current
tellraw @a [{text:"[会場の生成] ",color:"gold"},{text:"5つの会場を順に作り直します（地上→ネザー→地下→天空島→エンド）。終わるまで試合は始められません",color:"gold"}]
function oa:map/internal/rebuild_all/next
