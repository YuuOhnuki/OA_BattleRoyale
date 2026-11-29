# 1.9.276：ゆーの効果・反動を残さない
function oa:overwork/cleanup
effect give @s minecraft:instant_health 1 10 true
effect give @s minecraft:regeneration 3 4 true
execute in oa:practice run tp @s 0.5 65 35.5 180 0
title @s title {text:"KO！",color:"red",bold:true}
tellraw @a[tag=oa.spar] [{selector:"@s"},{text:" がKOされました！",color:"gold"}]
playsound minecraft:entity.player.death player @s ~ ~ ~ 1 1
