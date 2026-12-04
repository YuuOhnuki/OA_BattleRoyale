scoreboard players add #delete_wait oa.map2 1
scoreboard players set #ready oa.map2 1
execute unless loaded ~158 ~0 ~-162 run scoreboard players set #ready oa.map2 0
execute unless loaded ~158 ~0 ~-160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~158 ~0 ~-144 run scoreboard players set #ready oa.map2 0
execute unless loaded ~158 ~0 ~-128 run scoreboard players set #ready oa.map2 0
execute unless loaded ~160 ~0 ~-162 run scoreboard players set #ready oa.map2 0
execute unless loaded ~160 ~0 ~-160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~160 ~0 ~-144 run scoreboard players set #ready oa.map2 0
execute unless loaded ~160 ~0 ~-128 run scoreboard players set #ready oa.map2 0
execute unless loaded ~176 ~0 ~-162 run scoreboard players set #ready oa.map2 0
execute unless loaded ~176 ~0 ~-160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~176 ~0 ~-144 run scoreboard players set #ready oa.map2 0
execute unless loaded ~176 ~0 ~-128 run scoreboard players set #ready oa.map2 0
execute unless loaded ~192 ~0 ~-162 run scoreboard players set #ready oa.map2 0
execute unless loaded ~192 ~0 ~-160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~192 ~0 ~-144 run scoreboard players set #ready oa.map2 0
execute unless loaded ~192 ~0 ~-128 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 if score #delete_wait oa.map2 matches 300.. run return run function oa:map/internal/delete/failed
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/delete/wait 2t replace
function oa:map/internal/delete/apply/19
