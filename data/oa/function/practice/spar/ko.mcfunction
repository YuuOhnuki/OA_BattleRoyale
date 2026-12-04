# 1.9.303：プラグイン（menu/PracticeMenu の sparLethal）が、模擬戦の人が致死ダメージを受けたとき（ゆーを持っていないとき）にダメージを取り消して呼ぶ。
# 以前はデータパックの spar/tick が体力7以下でKOにしていて、ゆーで生き返っても体力7以下のままなら戻されていた
# 1.9.276：ゆーの効果・反動を残さない
function oa:overwork/cleanup
effect give @s minecraft:instant_health 1 10 true
effect give @s minecraft:regeneration 3 4 true
execute in oa:practice run tp @s 0.5 65 35.5 180 0
title @s title {text:"KO！",color:"red",bold:true}
tellraw @a[tag=oa.spar] [{selector:"@s"},{text:" がKOされました！",color:"gold"}]
playsound minecraft:entity.player.death player @s ~ ~ ~ 1 1
