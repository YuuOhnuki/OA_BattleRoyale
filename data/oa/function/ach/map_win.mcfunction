# 優勝者を実行者として呼ぶ。全マップ制覇。
# 1.9.293: マップごとの優勝の実績は削除。優勝の記録は画面に出ない進捗（map_*_win）に残し、ここで判定に使う。
execute if entity @s[tag=oa.practice] run return 0
execute if score #map oa.mapid matches 0 run advancement grant @s only oa:ach/map_br_win
execute if score #map oa.mapid matches 1 run advancement grant @s only oa:ach/map_nether_win
execute if score #map oa.mapid matches 2 run advancement grant @s only oa:ach/map_cave_win
execute if entity @s[advancements={oa:ach/map_br_win=true,oa:ach/map_nether_win=true,oa:ach/map_cave_win=true}] run function oa:ach/give {id:"map_all",name:"全マップ制覇"}
