scoreboard players set #ready oa.map2 1
execute unless loaded ~-82 ~0 ~-202 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-82 ~0 ~-192 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-82 ~0 ~-176 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-80 ~0 ~-202 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-80 ~0 ~-192 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-80 ~0 ~-176 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-64 ~0 ~-202 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-64 ~0 ~-192 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-64 ~0 ~-176 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-48 ~0 ~-202 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-48 ~0 ~-192 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-48 ~0 ~-176 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 1t replace
function oa:map/internal/tiles/apply/3
