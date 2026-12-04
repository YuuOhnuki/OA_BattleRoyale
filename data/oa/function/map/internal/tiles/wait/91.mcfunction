scoreboard players set #ready oa.map2 1
execute unless loaded ~-162 ~0 ~158 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-162 ~0 ~160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-162 ~0 ~176 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-162 ~0 ~192 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-160 ~0 ~158 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-160 ~0 ~160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-160 ~0 ~176 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-160 ~0 ~192 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-144 ~0 ~158 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-144 ~0 ~160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-144 ~0 ~176 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-144 ~0 ~192 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-128 ~0 ~158 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-128 ~0 ~160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-128 ~0 ~176 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-128 ~0 ~192 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 2t replace
function oa:map/internal/tiles/apply/91
