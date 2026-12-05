scoreboard players set #ready oa.map2 1
execute unless loaded ~-162 ~0 ~-162 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-162 ~0 ~-160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-162 ~0 ~-144 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-162 ~0 ~-128 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-160 ~0 ~-162 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-160 ~0 ~-160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-160 ~0 ~-144 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-160 ~0 ~-128 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-144 ~0 ~-162 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-144 ~0 ~-160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-144 ~0 ~-144 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-144 ~0 ~-128 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-128 ~0 ~-162 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-128 ~0 ~-160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-128 ~0 ~-144 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-128 ~0 ~-128 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 1t replace
function oa:map/internal/tiles/apply/11
