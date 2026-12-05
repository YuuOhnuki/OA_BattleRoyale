scoreboard players set #ready oa.map2 1
execute unless loaded ~-202 ~0 ~158 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-202 ~0 ~160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-202 ~0 ~176 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-202 ~0 ~192 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-192 ~0 ~158 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-192 ~0 ~160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-192 ~0 ~176 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-192 ~0 ~192 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-176 ~0 ~158 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-176 ~0 ~160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-176 ~0 ~176 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-176 ~0 ~192 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 1t replace
function oa:map/internal/tiles/apply/90
