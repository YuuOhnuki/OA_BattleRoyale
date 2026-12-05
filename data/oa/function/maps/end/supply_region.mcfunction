# 生成: scripts/build_map_end.py（直接編集しない）。空中補給の場所名（中心からの相対座標 #rx,#rz は br/supply/region で計算済み）。地図に名前が出る地点のうち、いちばん近い所と方角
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
scoreboard players add #rsx br.tmp 124
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players add #rsz br.tmp 124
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
scoreboard players remove #rsx br.tmp 126
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players add #rsz br.tmp 138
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
scoreboard players add #rsx br.tmp 130
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players remove #rsz br.tmp 120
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
scoreboard players remove #rsx br.tmp 122
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players remove #rsz br.tmp 122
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
scoreboard players add #rsx br.tmp 10
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players remove #rsz br.tmp 150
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
scoreboard players add #rsz br.tmp 40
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
scoreboard players add #rsx br.tmp 30
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players add #rsz br.tmp 150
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
scoreboard players add #rsx br.tmp 170
scoreboard players operation #rsz br.tmp = #rz br.tmp
scoreboard players add #rsz br.tmp 40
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
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "竜の祭壇のあたり"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "竜の祭壇の北"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "竜の祭壇の北東"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "竜の祭壇の東"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "竜の祭壇の南東"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "竜の祭壇の南"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "竜の祭壇の南西"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "竜の祭壇の西"
execute if score #rbi br.tmp matches 0 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "竜の祭壇の北西"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "異星の都市のあたり"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "異星の都市の北"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "異星の都市の北東"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "異星の都市の東"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "異星の都市の南東"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "異星の都市の南"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "異星の都市の南西"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "異星の都市の西"
execute if score #rbi br.tmp matches 1 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "異星の都市の北西"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "結晶の森のあたり"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "結晶の森の北"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "結晶の森の北東"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "結晶の森の東"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "結晶の森の南東"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "結晶の森の南"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "結晶の森の南西"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "結晶の森の西"
execute if score #rbi br.tmp matches 2 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "結晶の森の北西"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "浮岩の採掘場のあたり"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "浮岩の採掘場の北"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "浮岩の採掘場の北東"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "浮岩の採掘場の東"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "浮岩の採掘場の南東"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "浮岩の採掘場の南"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "浮岩の採掘場の南西"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "浮岩の採掘場の西"
execute if score #rbi br.tmp matches 3 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "浮岩の採掘場の北西"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "裂け目の研究所のあたり"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "裂け目の研究所の北"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "裂け目の研究所の北東"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "裂け目の研究所の東"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "裂け目の研究所の南東"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "裂け目の研究所の南"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "裂け目の研究所の南西"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "裂け目の研究所の西"
execute if score #rbi br.tmp matches 4 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "裂け目の研究所の北西"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "虚空の神殿のあたり"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "虚空の神殿の北"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "虚空の神殿の北東"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "虚空の神殿の東"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "虚空の神殿の南東"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "虚空の神殿の南"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "虚空の神殿の南西"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "虚空の神殿の西"
execute if score #rbi br.tmp matches 5 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "虚空の神殿の北西"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "低重力の台地のあたり"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "低重力の台地の北"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "低重力の台地の北東"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "低重力の台地の東"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "低重力の台地の南東"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "低重力の台地の南"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "低重力の台地の南西"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "低重力の台地の西"
execute if score #rbi br.tmp matches 6 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "低重力の台地の北西"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "紫の台地のあたり"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "紫の台地の北"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "紫の台地の北東"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "紫の台地の東"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "紫の台地の南東"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "紫の台地の南"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "紫の台地の南西"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "紫の台地の西"
execute if score #rbi br.tmp matches 7 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "紫の台地の北西"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 0 run data modify storage oa:supply region set value "発電塔のあたり"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 1 run data modify storage oa:supply region set value "発電塔の北"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 2 run data modify storage oa:supply region set value "発電塔の北東"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 3 run data modify storage oa:supply region set value "発電塔の東"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 4 run data modify storage oa:supply region set value "発電塔の南東"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 5 run data modify storage oa:supply region set value "発電塔の南"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 6 run data modify storage oa:supply region set value "発電塔の南西"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 7 run data modify storage oa:supply region set value "発電塔の西"
execute if score #rbi br.tmp matches 8 if score #rdir br.tmp matches 8 run data modify storage oa:supply region set value "発電塔の北西"
