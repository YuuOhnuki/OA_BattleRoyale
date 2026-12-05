scoreboard players set #ready oa.map2 1
execute unless loaded ~158 ~0 ~-82 run scoreboard players set #ready oa.map2 0
execute unless loaded ~158 ~0 ~-80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~158 ~0 ~-64 run scoreboard players set #ready oa.map2 0
execute unless loaded ~158 ~0 ~-48 run scoreboard players set #ready oa.map2 0
execute unless loaded ~160 ~0 ~-82 run scoreboard players set #ready oa.map2 0
execute unless loaded ~160 ~0 ~-80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~160 ~0 ~-64 run scoreboard players set #ready oa.map2 0
execute unless loaded ~160 ~0 ~-48 run scoreboard players set #ready oa.map2 0
execute unless loaded ~176 ~0 ~-82 run scoreboard players set #ready oa.map2 0
execute unless loaded ~176 ~0 ~-80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~176 ~0 ~-64 run scoreboard players set #ready oa.map2 0
execute unless loaded ~176 ~0 ~-48 run scoreboard players set #ready oa.map2 0
execute unless loaded ~192 ~0 ~-82 run scoreboard players set #ready oa.map2 0
execute unless loaded ~192 ~0 ~-80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~192 ~0 ~-64 run scoreboard players set #ready oa.map2 0
execute unless loaded ~192 ~0 ~-48 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 1t replace
function oa:map/internal/tiles/apply/39
