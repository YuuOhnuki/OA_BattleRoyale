# 生成: scripts/gen_cleanup_tiles.py（直接編集しない）
scoreboard players operation #tile_x br.clean = #base_x br.clean
scoreboard players operation #tile_z br.clean = #base_z br.clean
execute if score #quad br.clean matches 1 run scoreboard players add #tile_x br.clean 144
execute if score #quad br.clean matches 2 run scoreboard players add #tile_x br.clean 288
execute if score #quad br.clean matches 3 run scoreboard players add #tile_z br.clean 144
execute if score #quad br.clean matches 4 run scoreboard players add #tile_x br.clean 144
execute if score #quad br.clean matches 4 run scoreboard players add #tile_z br.clean 144
execute if score #quad br.clean matches 5 run scoreboard players add #tile_x br.clean 288
execute if score #quad br.clean matches 5 run scoreboard players add #tile_z br.clean 144
execute if score #quad br.clean matches 6 run scoreboard players add #tile_z br.clean 288
execute if score #quad br.clean matches 7 run scoreboard players add #tile_x br.clean 144
execute if score #quad br.clean matches 7 run scoreboard players add #tile_z br.clean 288
execute if score #quad br.clean matches 8 run scoreboard players add #tile_x br.clean 288
execute if score #quad br.clean matches 8 run scoreboard players add #tile_z br.clean 288
data modify storage oa:cleanup forced set value []
scoreboard players set #wait br.clean 0
scoreboard players set #settle br.clean 0
scoreboard players set #abort br.clean 0
function oa:br/cleanup/acquire_tile
execute if score #abort br.clean matches 1 run return run function oa:br/cleanup/abort
schedule function oa:br/cleanup/wait 1t replace
