# 1.9.285：激流のCT（5秒）は、プラグインが激流を使ったとき（PlayerRiptideEvent）に入れる。
# 以前は minecraft.used:minecraft.trident で数えていて、三叉槍の形で殴るだけでもCTが入っていた。
scoreboard players add @s oa.cd 0
execute if predicate oa:fish_wet run return run function oa:fish/riptide_wet
# 雨・水中以外：長押しで投げられる三叉槍（激流なし。投げたあとはプラグイン weapon/FishThrowService が手元へ戻す）
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{oa:{fthrow:1b}}] run item modify entity @s weapon.mainhand oa:fish_throw_on
