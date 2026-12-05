# 生成: scripts/build_map_cave.py（直接編集しない）。空中補給の場所名（中心からの相対座標 #rx,#rz は br/supply/region で計算済み）。地図に名前が出る地点のうち、いちばん近い所と方角
scoreboard players set #rbest br.tmp 2147483647
scoreboard players set #rbi br.tmp 0
scoreboard players set #rk_1 br.tmp -1
scoreboard players operation #rsx br.tmp = #rx br.tmp
scoreboard players remove #rsx br.tmp 0
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players remove #rsz br.tmp 0
scoreboard players operation #rdx br.tmp = #rsx br.tmp
scoreboard players operation #rdx br.tmp *= #rsx br.tmp
scoreboard players operation #rdz br.tmp = #rsz br.tmp
scoreboard players operation #rdz br.tmp *= #rsz br.tmp
scoreboard players operation #rdx br.tmp += #rdz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbx br.tmp = #rsx br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbz br.tmp = #rsz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players set #rbi br.tmp 0
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbest br.tmp = #rdx br.tmp
scoreboard players operation #rsx br.tmp = #rx br.tmp
scoreboard players add #rsx br.tmp 112
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players add #rsz br.tmp 98
scoreboard players operation #rdx br.tmp = #rsx br.tmp
scoreboard players operation #rdx br.tmp *= #rsx br.tmp
scoreboard players operation #rdz br.tmp = #rsz br.tmp
scoreboard players operation #rdz br.tmp *= #rsz br.tmp
scoreboard players operation #rdx br.tmp += #rdz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbx br.tmp = #rsx br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbz br.tmp = #rsz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players set #rbi br.tmp 1
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbest br.tmp = #rdx br.tmp
scoreboard players operation #rsx br.tmp = #rx br.tmp
scoreboard players remove #rsx br.tmp 118
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players add #rsz br.tmp 118
scoreboard players operation #rdx br.tmp = #rsx br.tmp
scoreboard players operation #rdx br.tmp *= #rsx br.tmp
scoreboard players operation #rdz br.tmp = #rsz br.tmp
scoreboard players operation #rdz br.tmp *= #rsz br.tmp
scoreboard players operation #rdx br.tmp += #rdz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbx br.tmp = #rsx br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbz br.tmp = #rsz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players set #rbi br.tmp 2
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbest br.tmp = #rdx br.tmp
scoreboard players operation #rsx br.tmp = #rx br.tmp
scoreboard players remove #rsx br.tmp 145
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players remove #rsz br.tmp 30
scoreboard players operation #rdx br.tmp = #rsx br.tmp
scoreboard players operation #rdx br.tmp *= #rsx br.tmp
scoreboard players operation #rdz br.tmp = #rsz br.tmp
scoreboard players operation #rdz br.tmp *= #rsz br.tmp
scoreboard players operation #rdx br.tmp += #rdz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbx br.tmp = #rsx br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbz br.tmp = #rsz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players set #rbi br.tmp 3
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbest br.tmp = #rdx br.tmp
scoreboard players operation #rsx br.tmp = #rx br.tmp
scoreboard players remove #rsx br.tmp 98
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players remove #rsz br.tmp 136
scoreboard players operation #rdx br.tmp = #rsx br.tmp
scoreboard players operation #rdx br.tmp *= #rsx br.tmp
scoreboard players operation #rdz br.tmp = #rsz br.tmp
scoreboard players operation #rdz br.tmp *= #rsz br.tmp
scoreboard players operation #rdx br.tmp += #rdz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbx br.tmp = #rsx br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbz br.tmp = #rsz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players set #rbi br.tmp 4
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbest br.tmp = #rdx br.tmp
scoreboard players operation #rsx br.tmp = #rx br.tmp
scoreboard players add #rsx br.tmp 118
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players remove #rsz br.tmp 118
scoreboard players operation #rdx br.tmp = #rsx br.tmp
scoreboard players operation #rdx br.tmp *= #rsx br.tmp
scoreboard players operation #rdz br.tmp = #rsz br.tmp
scoreboard players operation #rdz br.tmp *= #rsz br.tmp
scoreboard players operation #rdx br.tmp += #rdz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbx br.tmp = #rsx br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbz br.tmp = #rsz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players set #rbi br.tmp 5
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbest br.tmp = #rdx br.tmp
scoreboard players operation #rsx br.tmp = #rx br.tmp
scoreboard players remove #rsx br.tmp 6
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players add #rsz br.tmp 152
scoreboard players operation #rdx br.tmp = #rsx br.tmp
scoreboard players operation #rdx br.tmp *= #rsx br.tmp
scoreboard players operation #rdz br.tmp = #rsz br.tmp
scoreboard players operation #rdz br.tmp *= #rsz br.tmp
scoreboard players operation #rdx br.tmp += #rdz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbx br.tmp = #rsx br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbz br.tmp = #rsz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players set #rbi br.tmp 6
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbest br.tmp = #rdx br.tmp
scoreboard players operation #rsx br.tmp = #rx br.tmp
scoreboard players add #rsx br.tmp 160
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players remove #rsz br.tmp 16
scoreboard players operation #rdx br.tmp = #rsx br.tmp
scoreboard players operation #rdx br.tmp *= #rsx br.tmp
scoreboard players operation #rdz br.tmp = #rsz br.tmp
scoreboard players operation #rdz br.tmp *= #rsz br.tmp
scoreboard players operation #rdx br.tmp += #rdz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbx br.tmp = #rsx br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbz br.tmp = #rsz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players set #rbi br.tmp 7
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbest br.tmp = #rdx br.tmp
scoreboard players operation #rsx br.tmp = #rx br.tmp
scoreboard players remove #rsx br.tmp 4
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players remove #rsz br.tmp 160
scoreboard players operation #rdx br.tmp = #rsx br.tmp
scoreboard players operation #rdx br.tmp *= #rsx br.tmp
scoreboard players operation #rdz br.tmp = #rsz br.tmp
scoreboard players operation #rdz br.tmp *= #rsz br.tmp
scoreboard players operation #rdx br.tmp += #rdz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbx br.tmp = #rsx br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbz br.tmp = #rsz br.tmp
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players set #rbi br.tmp 8
execute if score #rdx br.tmp < #rbest br.tmp run scoreboard players operation #rbest br.tmp = #rdx br.tmp
scoreboard players set #rdir br.tmp 0
scoreboard players set #rk2 br.tmp 2
scoreboard players set #rk5 br.tmp 5
scoreboard players operation #rax br.tmp = #rbx br.tmp
execute if score #rax br.tmp matches ..-1 run scoreboard players operation #rax br.tmp *= #rk_1 br.tmp
scoreboard players operation #raz br.tmp = #rbz br.tmp
execute if score #raz br.tmp matches ..-1 run scoreboard players operation #raz br.tmp *= #rk_1 br.tmp
scoreboard players operation #ra2 br.tmp = #rax br.tmp
scoreboard players operation #ra2 br.tmp *= #rk2 br.tmp
scoreboard players operation #ra5 br.tmp = #rax br.tmp
scoreboard players operation #ra5 br.tmp *= #rk5 br.tmp
scoreboard players operation #rz2 br.tmp = #raz br.tmp
scoreboard players operation #rz2 br.tmp *= #rk2 br.tmp
scoreboard players operation #rz5 br.tmp = #raz br.tmp
scoreboard players operation #rz5 br.tmp *= #rk5 br.tmp
execute if score #rz5 br.tmp < #ra2 br.tmp if score #rbx br.tmp matches 1.. run scoreboard players set #rdir br.tmp 3
execute if score #rz5 br.tmp < #ra2 br.tmp if score #rbx br.tmp matches ..0 run scoreboard players set #rdir br.tmp 7
execute if score #ra5 br.tmp < #rz2 br.tmp if score #rbz br.tmp matches ..0 run scoreboard players set #rdir br.tmp 1
execute if score #ra5 br.tmp < #rz2 br.tmp if score #rbz br.tmp matches 1.. run scoreboard players set #rdir br.tmp 5
execute if score #rdir br.tmp matches 0 if score #rbx br.tmp matches 1.. if score #rbz br.tmp matches ..0 run scoreboard players set #rdir br.tmp 2
execute if score #rdir br.tmp matches 0 if score #rbx br.tmp matches 1.. if score #rbz br.tmp matches 1.. run scoreboard players set #rdir br.tmp 4
execute if score #rdir br.tmp matches 0 if score #rbx br.tmp matches ..0 if score #rbz br.tmp matches 1.. run scoreboard players set #rdir br.tmp 6
execute if score #rdir br.tmp matches 0 if score #rbx br.tmp matches ..0 if score #rbz br.tmp matches ..0 run scoreboard players set #rdir br.tmp 8
execute if score #rbest br.tmp matches ..3025 run scoreboard players set #rdir br.tmp 0
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "地底の大広場のあたり"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "地底の大広場の北"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "地底の大広場の北東"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "地底の大広場の東"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "地底の大広場の南東"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "地底の大広場の南"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "地底の大広場の南西"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "地底の大広場の西"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "地底の大広場の北西"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "地底都市のあたり"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "地底都市の北"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "地底都市の北東"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "地底都市の東"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "地底都市の南東"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "地底都市の南"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "地底都市の南西"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "地底都市の西"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "地底都市の北西"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "紫水晶の晶洞のあたり"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "紫水晶の晶洞の北"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "紫水晶の晶洞の北東"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "紫水晶の晶洞の東"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "紫水晶の晶洞の南東"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "紫水晶の晶洞の南"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "紫水晶の晶洞の南西"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "紫水晶の晶洞の西"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "紫水晶の晶洞の北西"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "廃坑のあたり"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "廃坑の北"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "廃坑の北東"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "廃坑の東"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "廃坑の南東"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "廃坑の南"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "廃坑の南西"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "廃坑の西"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "廃坑の北西"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "地底湖のあたり"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "地底湖の北"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "地底湖の北東"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "地底湖の東"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "地底湖の南東"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "地底湖の南"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "地底湖の南西"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "地底湖の西"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "地底湖の北西"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "古代遺跡のあたり"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "古代遺跡の北"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "古代遺跡の北東"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "古代遺跡の東"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "古代遺跡の南東"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "古代遺跡の南"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "古代遺跡の南西"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "古代遺跡の西"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "古代遺跡の北西"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "地底鉄道の駅のあたり"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "地底鉄道の駅の北"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "地底鉄道の駅の北東"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "地底鉄道の駅の東"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "地底鉄道の駅の南東"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "地底鉄道の駅の南"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "地底鉄道の駅の南西"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "地底鉄道の駅の西"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "地底鉄道の駅の北西"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "鍾乳洞のあたり"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "鍾乳洞の北"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "鍾乳洞の北東"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "鍾乳洞の東"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "鍾乳洞の南東"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "鍾乳洞の南"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "鍾乳洞の南西"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "鍾乳洞の西"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "鍾乳洞の北西"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "繁茂した洞窟のあたり"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "繁茂した洞窟の北"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "繁茂した洞窟の北東"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "繁茂した洞窟の東"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "繁茂した洞窟の南東"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "繁茂した洞窟の南"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "繁茂した洞窟の南西"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "繁茂した洞窟の西"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "繁茂した洞窟の北西"
