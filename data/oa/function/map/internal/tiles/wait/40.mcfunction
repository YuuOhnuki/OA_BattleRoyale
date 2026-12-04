scoreboard players set #ready oa.map2 1
execute unless loaded ~-200 ~0 ~-40 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-200 ~0 ~-32 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-200 ~0 ~-16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-192 ~0 ~-40 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-192 ~0 ~-32 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-192 ~0 ~-16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-176 ~0 ~-40 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-176 ~0 ~-32 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-176 ~0 ~-16 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 2t replace
function oa:map/internal/tiles/apply/40
