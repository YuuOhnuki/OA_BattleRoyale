# 1.9.296: TDM の防具を最低でも全身そろえる（生存中、毎tick）。胴・脚・足は束縛の呪いで外せない。
# 頭は固有武器（キリングのお面・ゆうあ・らじ）と入れ替わるので外せる。頭が空いたら、預かっていた兜を消して今の段階の兜（なければチェーン）をかぶせる
execute if items entity @s armor.head * if items entity @s armor.chest * if items entity @s armor.legs * if items entity @s armor.feet * run return 0
clear @s *[minecraft:custom_data~{oa_tdm_armor:1b}]
execute if score @s tdm.armor matches 2 run return run function oa:tdm/armor/diamond
execute if score @s tdm.armor matches 1 run return run function oa:tdm/armor/iron
function oa:tdm/armor/chain
