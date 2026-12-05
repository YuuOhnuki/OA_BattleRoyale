scoreboard players set #ready oa.map2 1
execute unless loaded ~-2 ~0 ~-82 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-2 ~0 ~-80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-2 ~0 ~-64 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-2 ~0 ~-48 run scoreboard players set #ready oa.map2 0
execute unless loaded ~0 ~0 ~-82 run scoreboard players set #ready oa.map2 0
execute unless loaded ~0 ~0 ~-80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~0 ~0 ~-64 run scoreboard players set #ready oa.map2 0
execute unless loaded ~0 ~0 ~-48 run scoreboard players set #ready oa.map2 0
execute unless loaded ~16 ~0 ~-82 run scoreboard players set #ready oa.map2 0
execute unless loaded ~16 ~0 ~-80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~16 ~0 ~-64 run scoreboard players set #ready oa.map2 0
execute unless loaded ~16 ~0 ~-48 run scoreboard players set #ready oa.map2 0
execute unless loaded ~32 ~0 ~-82 run scoreboard players set #ready oa.map2 0
execute unless loaded ~32 ~0 ~-80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~32 ~0 ~-64 run scoreboard players set #ready oa.map2 0
execute unless loaded ~32 ~0 ~-48 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 1t replace
function oa:map/internal/tiles/apply/35
