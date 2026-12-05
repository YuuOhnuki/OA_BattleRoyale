scoreboard players set #ready oa.map2 1
execute unless loaded ~-82 ~0 ~-122 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-82 ~0 ~-112 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-82 ~0 ~-96 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-80 ~0 ~-122 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-80 ~0 ~-112 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-80 ~0 ~-96 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-64 ~0 ~-122 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-64 ~0 ~-112 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-64 ~0 ~-96 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-48 ~0 ~-122 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-48 ~0 ~-112 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-48 ~0 ~-96 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 1t replace
function oa:map/internal/tiles/apply/23
