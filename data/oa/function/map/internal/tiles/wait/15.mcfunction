scoreboard players set #ready oa.map2 1
execute unless loaded ~-2 ~0 ~-162 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-2 ~0 ~-160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-2 ~0 ~-144 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-2 ~0 ~-128 run scoreboard players set #ready oa.map2 0
execute unless loaded ~0 ~0 ~-162 run scoreboard players set #ready oa.map2 0
execute unless loaded ~0 ~0 ~-160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~0 ~0 ~-144 run scoreboard players set #ready oa.map2 0
execute unless loaded ~0 ~0 ~-128 run scoreboard players set #ready oa.map2 0
execute unless loaded ~16 ~0 ~-162 run scoreboard players set #ready oa.map2 0
execute unless loaded ~16 ~0 ~-160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~16 ~0 ~-144 run scoreboard players set #ready oa.map2 0
execute unless loaded ~16 ~0 ~-128 run scoreboard players set #ready oa.map2 0
execute unless loaded ~32 ~0 ~-162 run scoreboard players set #ready oa.map2 0
execute unless loaded ~32 ~0 ~-160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~32 ~0 ~-144 run scoreboard players set #ready oa.map2 0
execute unless loaded ~32 ~0 ~-128 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 1t replace
function oa:map/internal/tiles/apply/15
