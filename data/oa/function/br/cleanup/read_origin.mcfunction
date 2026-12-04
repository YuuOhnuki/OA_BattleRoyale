# 生成: scripts/gen_cleanup_tiles.py（直接編集しない）
execute store result score #base_x br.clean run data get storage oa:br center.x
execute store result score #base_z br.clean run data get storage oa:br center.z
scoreboard players remove #base_x br.clean 210
scoreboard players remove #base_z br.clean 210
function oa:br/cleanup/origin
