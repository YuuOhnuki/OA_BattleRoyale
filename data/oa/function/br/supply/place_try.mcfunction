scoreboard players add #sup_try br.tmp 1
$execute unless score #map oa.mapid matches 2..4 store success score #sp_ok br.flag run spreadplayers $(x) $(z) 0 $(range) false @e[type=minecraft:marker,tag=br.supply_new]
# 1.9.230：天空島・エンドは上から床を探す（under 120）。島のない列では奈落に置かれるので ground_ok で落とす
$execute if score #map oa.mapid matches 3..4 store success score #sp_ok br.flag run spreadplayers $(x) $(z) 0 $(range) under 120 false @e[type=minecraft:marker,tag=br.supply_new]
# 1.9.167: 洞窟は天井より下の床を探す（under 76）。岩だけの列では奈落に置かれるので ground_ok で落とす
$execute if score #map oa.mapid matches 2 store success score #sp_ok br.flag run spreadplayers $(x) $(z) 0 $(range) under 76 false @e[type=minecraft:marker,tag=br.supply_new]
execute if score #sp_ok br.flag matches 1 run scoreboard players set #ok br.flag 1
scoreboard players set #sup_good br.tmp 0
execute if score #sp_ok br.flag matches 1 as @e[type=minecraft:marker,tag=br.supply_new,limit=1] at @s run function oa:br/supply/ground_ok
# 1.9.186: 中心に近すぎる場所は選び直す
execute if score #sup_good br.tmp matches 1 as @e[type=minecraft:marker,tag=br.supply_new,limit=1] run function oa:br/supply/far_check
# 1.9.261：観戦者の投票（#sup_vote br.tmp 1北東 2北西 3南東 4南西。プラグインが書く）の方角でなければ選び直す。選び直しが続いたら方角は無視
execute if score #sup_good br.tmp matches 1 if score #sup_vote br.tmp matches 1..4 if score #sup_try br.tmp matches ..14 as @e[type=minecraft:marker,tag=br.supply_new,limit=1] run function oa:br/supply/vote_check
execute if score #sup_good br.tmp matches 1 run return 1
# 1.9.308：屋根の上を避ける検査を足したので、地上・ネザーも40回まで（以前は20回）
execute if score #sup_try br.tmp matches 40.. unless score #map oa.mapid matches 2..4 run return 0
# 1.9.186: 洞窟は80回まで（以前は40回）
execute if score #sup_try br.tmp matches 80.. run return 0
function oa:br/supply/place_try with storage oa:br_spawn
