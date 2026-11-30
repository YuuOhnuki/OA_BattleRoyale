# 1.9.285：激流のCT（5秒）は、プラグインが激流を使ったとき（PlayerRiptideEvent）に入れる。
# 以前は minecraft.used:minecraft.trident で数えていて、三叉槍の形で殴るだけでもCTが入っていた。
scoreboard players add @s oa.cd 0
execute if predicate oa:fish_wet run return run function oa:fish/riptide_wet
# 雨・水中以外：長押しできる形（1.9.286：棒＋consumable。1.9.288：構えはトライデントと同じ trident（spear は新しい槍の構え）。1.9.287：にんじん付きの棒は独自の右クリック処理で consumable が効かず投げられなかった。離すとプラグイン weapon/FishThrowService が大きな魚を飛ばし、当たると手元へ戻す）
execute unless items entity @s weapon.mainhand *[minecraft:custom_data~{oa:{fthrow4:1b}}] run item modify entity @s weapon.mainhand oa:fish_throw_on
