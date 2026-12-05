scoreboard players set #ready oa.map2 1
execute unless loaded ~-162 ~0 ~-2 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-162 ~0 ~0 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-162 ~0 ~16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-162 ~0 ~32 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-160 ~0 ~-2 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-160 ~0 ~0 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-160 ~0 ~16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-160 ~0 ~32 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-144 ~0 ~-2 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-144 ~0 ~0 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-144 ~0 ~16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-144 ~0 ~32 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-128 ~0 ~-2 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-128 ~0 ~0 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-128 ~0 ~16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-128 ~0 ~32 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 1t replace
function oa:map/internal/tiles/apply/51
