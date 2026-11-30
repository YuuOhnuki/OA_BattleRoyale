# 1.9.289：色付きの粒は、武器の名前の色（scripts/weapon_catalog.py の COLORS）にそろえる
particle minecraft:end_rod ~ ~0.8 ~ 0.2 0.4 0.2 0.01 5 normal @a[tag=oa.player,distance=..32]
particle minecraft:end_rod ~ ~1.8 ~ 0.05 0.2 0.05 0 2 normal @a[tag=oa.player,distance=..32]
execute if data entity @s Item.components."minecraft:custom_data".oa{kind:1} run particle minecraft:dust{"color":[0.992,0.773,0.976],"scale":1.8} ~ ~0.5 ~ 0.35 0.15 0.35 0 8 normal @a[tag=oa.player,distance=..32]
execute if data entity @s Item.components."minecraft:custom_data".oa{kind:2} run particle minecraft:dust{"color":[0.145,0.161,1],"scale":1.8} ~ ~0.5 ~ 0.35 0.15 0.35 0 8 normal @a[tag=oa.player,distance=..32]
execute if data entity @s Item.components."minecraft:custom_data".oa{kind:3} run particle minecraft:dust{"color":[1,0.678,0.161],"scale":1.8} ~ ~0.5 ~ 0.35 0.15 0.35 0 8 normal @a[tag=oa.player,distance=..32]
execute if data entity @s Item.components."minecraft:custom_data".oa{kind:4} run particle minecraft:dust{"color":[0.71,0.71,0.761],"scale":1.8} ~ ~0.5 ~ 0.35 0.15 0.35 0 8 normal @a[tag=oa.player,distance=..32]
execute if data entity @s Item.components."minecraft:custom_data".oa{kind:5} run particle minecraft:dust{"color":[0.553,0.349,1],"scale":1.8} ~ ~0.5 ~ 0.35 0.15 0.35 0 8 normal @a[tag=oa.player,distance=..32]
execute if data entity @s Item.components."minecraft:custom_data".oa{kind:6} run particle minecraft:dust{"color":[0.396,1,0.941],"scale":1.8} ~ ~0.5 ~ 0.35 0.15 0.35 0 8 normal @a[tag=oa.player,distance=..32]

execute if data entity @s Item.components."minecraft:custom_data".oa{kind:7} run particle minecraft:dust{"color":[0.522,0.11,0.11],"scale":1.8} ~ ~0.5 ~ 0.35 0.15 0.35 0 8 normal @a[tag=oa.player,distance=..32]
execute if data entity @s Item.components."minecraft:custom_data".oa{kind:8} run particle minecraft:dust{color:[0.318,0.773,1],scale:1.8} ~ ~0.5 ~ 0.35 0.15 0.35 0 8 normal @a[tag=oa.player,distance=..32]

execute if data entity @s Item.components."minecraft:custom_data".oa{kind:9} run particle minecraft:dust{color:[0.071,0.659,0.561],scale:1.7} ~ ~0.5 ~ 0.35 0.2 0.35 0 8 normal @a[tag=oa.player,distance=..32]
# 1.9.289：いとり（昭心）にも名前の色の粒
execute if data entity @s Item.components."minecraft:custom_data".oa{kind:10} run particle minecraft:dust{color:[0,0.427,1],scale:1.8} ~ ~0.5 ~ 0.35 0.15 0.35 0 8 normal @a[tag=oa.player,distance=..32]
