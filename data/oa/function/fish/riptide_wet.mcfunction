# 1.9.290：雨が降っていれば屋根の下でも激流の形（以前は空が見える所だけで、屋根・木の下で投げる形に切り替わっていた）。激流を使える形は光る。
# 1.9.285：水中・雨の中。CTがなければ激流IIの三叉槍、CT中は使えない形（にんじん付きの棒）
execute unless score @s oa.cd matches 1.. unless items entity @s weapon.mainhand *[minecraft:custom_data~{oa:{riptide1916:1b,rip2:1b,rip3:1b}}] run item modify entity @s weapon.mainhand oa:fish_riptide_on
execute if score @s oa.cd matches 1.. unless items entity @s weapon.mainhand minecraft:carrot_on_a_stick run item modify entity @s weapon.mainhand oa:fish_riptide_off
