# 1.9.285：水中・雨の中。CTがなければ激流IIの三叉槍、CT中は使えない形（にんじん付きの棒）
execute unless score @s oa.cd matches 1.. unless items entity @s weapon.mainhand *[minecraft:custom_data~{oa:{riptide1916:1b,rip2:1b}}] run item modify entity @s weapon.mainhand oa:fish_riptide_on
execute if score @s oa.cd matches 1.. unless items entity @s weapon.mainhand minecraft:carrot_on_a_stick run item modify entity @s weapon.mainhand oa:fish_riptide_off
