scoreboard players set #ready oa.map2 1
execute unless loaded ~-2 ~0 ~-2 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-2 ~0 ~0 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-2 ~0 ~16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-2 ~0 ~32 run scoreboard players set #ready oa.map2 0
execute unless loaded ~0 ~0 ~-2 run scoreboard players set #ready oa.map2 0
execute unless loaded ~0 ~0 ~0 run scoreboard players set #ready oa.map2 0
execute unless loaded ~0 ~0 ~16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~0 ~0 ~32 run scoreboard players set #ready oa.map2 0
execute unless loaded ~16 ~0 ~-2 run scoreboard players set #ready oa.map2 0
execute unless loaded ~16 ~0 ~0 run scoreboard players set #ready oa.map2 0
execute unless loaded ~16 ~0 ~16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~16 ~0 ~32 run scoreboard players set #ready oa.map2 0
execute unless loaded ~32 ~0 ~-2 run scoreboard players set #ready oa.map2 0
execute unless loaded ~32 ~0 ~0 run scoreboard players set #ready oa.map2 0
execute unless loaded ~32 ~0 ~16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~32 ~0 ~32 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 2t replace
function oa:map/internal/tiles/apply/55
