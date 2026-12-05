scoreboard players set #ready oa.map2 1
execute unless loaded ~-82 ~0 ~-2 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-82 ~0 ~0 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-82 ~0 ~16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-82 ~0 ~32 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-80 ~0 ~-2 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-80 ~0 ~0 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-80 ~0 ~16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-80 ~0 ~32 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-64 ~0 ~-2 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-64 ~0 ~0 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-64 ~0 ~16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-64 ~0 ~32 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-48 ~0 ~-2 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-48 ~0 ~0 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-48 ~0 ~16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-48 ~0 ~32 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 1t replace
function oa:map/internal/tiles/apply/53
