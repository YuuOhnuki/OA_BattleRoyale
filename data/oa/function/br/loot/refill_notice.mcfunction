title @a[tag=br.playing] times 5 45 10
title @a[tag=br.playing] subtitle {text:"中身を強化して補充しました",color:"yellow"}
title @a[tag=br.playing] title {text:"チェスト補充！",color:"gold"}
execute as @a[tag=br.playing] at @s run playsound minecraft:block.chest.open player @s ~ ~ ~ 1 1

tellraw @a[tag=br.playing] {text:"◆ チェスト補充",color:"gold"}
# 1.9.294: 再補充で会場のすべてのチェストを「未開封」に戻す（読み込まれていない所の目印もスコアで。プラグインの ChestGlowService が全員にふたを閉じる合図を送る）。
#   中身の補充は、これまでどおり目印が読み込まれたときに chest_tick → chest_upgrade が行う
scoreboard players set * br.opened 0
