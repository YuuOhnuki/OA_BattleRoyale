# 1.9.308：お題は23種類（うち［難］7種類。ごほうびに「ゆー：オーバーワーク」）。24「固有武器を2種類同時に持つ」はユーザーの指示で抽選から外した（判定の行は残す）。1.9.261 は24種類、1.9.223 は12種類
execute store result score #mission br.tmp run random value 1..23
function oa:br/mission/name
execute as @a[tag=br.playing] run function oa:br/mission/reset
# 1.9.186: 表示は br/intro（試合開始の案内の中）
