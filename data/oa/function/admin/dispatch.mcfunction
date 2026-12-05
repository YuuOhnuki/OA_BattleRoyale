execute unless entity @s[tag=br.admin] run return run tellraw @s {text:"管理者未登録です。OPが初回だけ /function oa:admin を実行してください。",color:"red"}
execute if score @s oa.admin matches 20..28 run function oa:test/join
execute if score @s oa.admin matches 36..37 run function oa:test/join
execute if score @s oa.admin matches 1 run function oa:admin/menu
execute if score @s oa.admin matches 2 run function oa:admin/status
execute if score @s oa.admin matches 3 run function oa:map/create
execute if score @s oa.admin matches 4 run function oa:lobby/create
execute if score @s oa.admin matches 5 run function oa:br/start_solo
execute if score @s oa.admin matches 6 run function oa:br/start_team
execute if score @s oa.admin matches 7 run function oa:br/finish
execute if score @s oa.admin matches 9 run function oa:give/bat
execute if score @s oa.admin matches 10 run function oa:give/stick
execute if score @s oa.admin matches 11 run function oa:map/pause
execute if score @s oa.admin matches 12 run function oa:map/resume
execute if score @s oa.admin matches 13 if score #state br.state matches 0 run function oa:map/rebuild
execute if score @s oa.admin matches 18 if score #state br.state matches 0 run function oa:map/rebuild_all
execute if score @s oa.admin matches 14 run function oa:lobby/upgrade
execute if score @s oa.admin matches 16 run function oa:admin/book
execute if score @s oa.admin matches 17 run function oa:give/buffs

execute if score @s oa.admin matches 20 run function oa:give/yuua

execute if score @s oa.admin matches 21 run function oa:give/pichipichi

execute if score @s oa.admin matches 22 run function oa:give/lazi

execute if score @s oa.admin matches 23 run function oa:give/nero

execute if score @s oa.admin matches 24 run function oa:give/killing

execute if score @s oa.admin matches 25 run function oa:give/yuttari

execute if score @s oa.admin matches 26 run function oa:give/hotchikisu

execute if score @s oa.admin matches 27 run function oa:give/komame

execute if score @s oa.admin matches 28 run function oa:give/overwork

execute if score @s oa.admin matches 29 run function oa:br/center

execute if score @s oa.admin matches 30 run function oa:admin/generated_center

execute if score @s oa.admin matches 31 run function oa:map/teleport

execute if score @s oa.admin matches 32 run function oa:lobby/return

execute if score @s oa.admin matches 33 run function oa:admin/defaults

execute if score @s oa.admin matches 34 run function oa:admin/projectile_check

execute if score @s oa.admin matches 35 run function oa:admin/players/menu

execute if score @s oa.admin matches 36 run function oa:give/tayayuyu

execute if score @s oa.admin matches 37 run function oa:give/furoball

execute if score @s oa.admin matches 38 run function oa:admin/control/self_menu
execute if score @s oa.admin matches 39 run function oa:admin/control/self_revive

execute if score @s oa.admin matches 40 run function oa:debug/start
execute if score @s oa.admin matches 41 run function oa:debug/book

execute if score @s oa.admin matches 42 run loot give @s loot oa:debug/bandage
execute if score @s oa.admin matches 43 run loot give @s loot oa:debug/kit
execute if score @s oa.admin matches 44 run give @s minecraft:snowball[minecraft:max_stack_size=64] 16
execute if score @s oa.admin matches 45 run give @s minecraft:egg[minecraft:max_stack_size=64] 16

execute if score @s oa.admin matches 46 run function oa:lobby/gallery/update

execute if score @s oa.admin matches 47 run function oa:admin/delete_lobby
execute if score @s oa.admin matches 48 run function oa:map/delete
execute if score @s oa.admin matches 49 run function oa:br/border/auto

execute if score @s oa.admin matches 51 run function oa:admin/update_skins

execute if score @s oa.admin matches 53 run function oa:test/join
execute if score @s oa.admin matches 53 run function oa:give/itori

# 54-57 は旧ボタン（管理ブックからは外した）。選択中のマップが対象で、メッセージにマップ名を表示する
execute if score @s oa.admin matches 54 at @s run function oa:br/spawn_points/add

execute if score @s oa.admin matches 55 at @s run function oa:br/spawn_points/list

execute if score @s oa.admin matches 56 at @s run function oa:br/spawn_points/remove

execute if score @s oa.admin matches 57 at @s run function oa:br/spawn_points/clear

execute if score @s oa.admin matches 58 run function oa:practice/create

# 1.9.111: マップ別の操作（地上=60..71、ネザー=80..91）。旧コード 3/13/29-31/48/49/54-57 は「選択中のマップ」が対象
execute if score @s oa.admin matches 60 run function oa:map/do {key:"br",op:"teleport"}
execute if score @s oa.admin matches 61 run function oa:map/do {key:"br",op:"create"}
execute if score @s oa.admin matches 62 run function oa:map/do {key:"br",op:"rebuild"}
execute if score @s oa.admin matches 63 run function oa:map/do {key:"br",op:"delete"}
execute if score @s oa.admin matches 64 run function oa:map/do {key:"br",op:"center"}
execute if score @s oa.admin matches 65 run function oa:map/do {key:"br",op:"gen_center"}
execute if score @s oa.admin matches 66 run function oa:map/do {key:"br",op:"border"}
execute if score @s oa.admin matches 67 run function oa:map/do {key:"br",op:"sp_add"}
execute if score @s oa.admin matches 68 run function oa:map/do {key:"br",op:"sp_list"}
execute if score @s oa.admin matches 69 run function oa:map/do {key:"br",op:"sp_remove"}
execute if score @s oa.admin matches 70 run function oa:map/do {key:"br",op:"sp_clear"}
execute if score @s oa.admin matches 71 run function oa:map/do {key:"br",op:"select"}
execute if score @s oa.admin matches 80 run function oa:map/do {key:"nether",op:"teleport"}
execute if score @s oa.admin matches 81 run function oa:map/do {key:"nether",op:"create"}
execute if score @s oa.admin matches 82 run function oa:map/do {key:"nether",op:"rebuild"}
execute if score @s oa.admin matches 83 run function oa:map/do {key:"nether",op:"delete"}
execute if score @s oa.admin matches 84 run function oa:map/do {key:"nether",op:"center"}
execute if score @s oa.admin matches 85 run function oa:map/do {key:"nether",op:"gen_center"}
execute if score @s oa.admin matches 86 run function oa:map/do {key:"nether",op:"border"}
execute if score @s oa.admin matches 87 run function oa:map/do {key:"nether",op:"sp_add"}
execute if score @s oa.admin matches 88 run function oa:map/do {key:"nether",op:"sp_list"}
execute if score @s oa.admin matches 89 run function oa:map/do {key:"nether",op:"sp_remove"}
execute if score @s oa.admin matches 90 run function oa:map/do {key:"nether",op:"sp_clear"}
execute if score @s oa.admin matches 91 run function oa:map/do {key:"nether",op:"select"}
# 1.9.167: 洞窟マップ（100〜111、並びはネザーの80〜91と同じ）
execute if score @s oa.admin matches 100 run function oa:map/do {key:"cave",op:"teleport"}
execute if score @s oa.admin matches 101 run function oa:map/do {key:"cave",op:"create"}
execute if score @s oa.admin matches 102 run function oa:map/do {key:"cave",op:"rebuild"}
execute if score @s oa.admin matches 103 run function oa:map/do {key:"cave",op:"delete"}
execute if score @s oa.admin matches 104 run function oa:map/do {key:"cave",op:"center"}
execute if score @s oa.admin matches 105 run function oa:map/do {key:"cave",op:"gen_center"}
execute if score @s oa.admin matches 106 run function oa:map/do {key:"cave",op:"border"}
execute if score @s oa.admin matches 107 run function oa:map/do {key:"cave",op:"sp_add"}
execute if score @s oa.admin matches 108 run function oa:map/do {key:"cave",op:"sp_list"}
execute if score @s oa.admin matches 109 run function oa:map/do {key:"cave",op:"sp_remove"}
execute if score @s oa.admin matches 110 run function oa:map/do {key:"cave",op:"sp_clear"}
execute if score @s oa.admin matches 111 run function oa:map/do {key:"cave",op:"select"}
execute if score @s oa.admin matches 120 run function oa:map/do {key:"sky",op:"teleport"}
execute if score @s oa.admin matches 121 run function oa:map/do {key:"sky",op:"create"}
execute if score @s oa.admin matches 122 run function oa:map/do {key:"sky",op:"rebuild"}
execute if score @s oa.admin matches 123 run function oa:map/do {key:"sky",op:"delete"}
execute if score @s oa.admin matches 124 run function oa:map/do {key:"sky",op:"center"}
execute if score @s oa.admin matches 125 run function oa:map/do {key:"sky",op:"gen_center"}
execute if score @s oa.admin matches 126 run function oa:map/do {key:"sky",op:"border"}
execute if score @s oa.admin matches 127 run function oa:map/do {key:"sky",op:"sp_add"}
execute if score @s oa.admin matches 128 run function oa:map/do {key:"sky",op:"sp_list"}
execute if score @s oa.admin matches 129 run function oa:map/do {key:"sky",op:"sp_remove"}
execute if score @s oa.admin matches 130 run function oa:map/do {key:"sky",op:"sp_clear"}
execute if score @s oa.admin matches 131 run function oa:map/do {key:"sky",op:"select"}
execute if score @s oa.admin matches 140 run function oa:map/do {key:"end",op:"teleport"}
execute if score @s oa.admin matches 141 run function oa:map/do {key:"end",op:"create"}
execute if score @s oa.admin matches 142 run function oa:map/do {key:"end",op:"rebuild"}
execute if score @s oa.admin matches 143 run function oa:map/do {key:"end",op:"delete"}
execute if score @s oa.admin matches 144 run function oa:map/do {key:"end",op:"center"}
execute if score @s oa.admin matches 145 run function oa:map/do {key:"end",op:"gen_center"}
execute if score @s oa.admin matches 146 run function oa:map/do {key:"end",op:"border"}
execute if score @s oa.admin matches 147 run function oa:map/do {key:"end",op:"sp_add"}
execute if score @s oa.admin matches 148 run function oa:map/do {key:"end",op:"sp_list"}
execute if score @s oa.admin matches 149 run function oa:map/do {key:"end",op:"sp_remove"}
execute if score @s oa.admin matches 150 run function oa:map/do {key:"end",op:"sp_clear"}
execute if score @s oa.admin matches 151 run function oa:map/do {key:"end",op:"select"}
# 1.9.242：初心者救済モードの切り替え
execute if score @s oa.admin matches 160 run function oa:admin/rescue/toggle
