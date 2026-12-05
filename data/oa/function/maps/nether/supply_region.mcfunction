# 生成: scripts/build_map_nether.py（直接編集しない）。空中補給の場所名（中心からの相対座標 #rx,#rz は br/supply/region で計算済み）。地図に名前が出る地点のうち、いちばん近い所と方角
scoreboard players set #rbest br.tmp 2147483647
scoreboard players set #rbi br.tmp 0
scoreboard players set #rk_1 br.tmp -1
scoreboard players operation #rsx br.tmp = #rx br.tmp
scoreboard players remove #rsx br.tmp 12
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players remove #rsz br.tmp 12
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
scoreboard players add #rsx br.tmp 28
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players add #rsz br.tmp 68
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
scoreboard players remove #rsx br.tmp 12
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players remove #rsz br.tmp 70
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
scoreboard players add #rsx br.tmp 150
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players remove #rsz br.tmp 0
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
scoreboard players remove #rsx br.tmp 150
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players add #rsz br.tmp 20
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
scoreboard players add #rsx br.tmp 128
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players add #rsz br.tmp 128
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
scoreboard players remove #rsx br.tmp 150
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players remove #rsz br.tmp 160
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
scoreboard players add #rsx br.tmp 140
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players remove #rsz br.tmp 130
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
scoreboard players remove #rsx br.tmp 140
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players add #rsz br.tmp 140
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
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "巨大溶岩動力施設のあたり"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "巨大溶岩動力施設の北"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "巨大溶岩動力施設の北東"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "巨大溶岩動力施設の東"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "巨大溶岩動力施設の南東"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "巨大溶岩動力施設の南"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "巨大溶岩動力施設の南西"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "巨大溶岩動力施設の西"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "巨大溶岩動力施設の北西"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "精錬地区のあたり"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "精錬地区の北"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "精錬地区の北東"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "精錬地区の東"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "精錬地区の南東"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "精錬地区の南"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "精錬地区の南西"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "精錬地区の西"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "精錬地区の北西"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "労働者の居住区のあたり"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "労働者の居住区の北"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "労働者の居住区の北東"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "労働者の居住区の東"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "労働者の居住区の南東"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "労働者の居住区の南"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "労働者の居住区の南西"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "労働者の居住区の西"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "労働者の居住区の北西"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "物流地区のあたり"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "物流地区の北"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "物流地区の北東"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "物流地区の東"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "物流地区の南東"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "物流地区の南"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "物流地区の南西"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "物流地区の西"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "物流地区の北西"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "発電地区のあたり"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "発電地区の北"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "発電地区の北東"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "発電地区の東"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "発電地区の南東"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "発電地区の南"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "発電地区の南西"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "発電地区の西"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "発電地区の北西"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "巨大火山のあたり"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "巨大火山の北"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "巨大火山の北東"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "巨大火山の東"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "巨大火山の南東"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "巨大火山の南"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "巨大火山の南西"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "巨大火山の西"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "巨大火山の北西"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "崩壊した工場群のあたり"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "崩壊した工場群の北"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "崩壊した工場群の北東"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "崩壊した工場群の東"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "崩壊した工場群の南東"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "崩壊した工場群の南"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "崩壊した工場群の南西"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "崩壊した工場群の西"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "崩壊した工場群の北西"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "真紅の森のあたり"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "真紅の森の北"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "真紅の森の北東"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "真紅の森の東"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "真紅の森の南東"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "真紅の森の南"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "真紅の森の南西"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "真紅の森の西"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "真紅の森の北西"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "玄武岩の峡谷のあたり"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "玄武岩の峡谷の北"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "玄武岩の峡谷の北東"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "玄武岩の峡谷の東"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "玄武岩の峡谷の南東"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "玄武岩の峡谷の南"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "玄武岩の峡谷の南西"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "玄武岩の峡谷の西"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "玄武岩の峡谷の北西"
