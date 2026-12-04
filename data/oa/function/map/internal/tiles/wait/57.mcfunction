scoreboard players set #ready oa.map2 1
execute unless loaded ~78 ~0 ~-2 run scoreboard players set #ready oa.map2 0
execute unless loaded ~78 ~0 ~0 run scoreboard players set #ready oa.map2 0
execute unless loaded ~78 ~0 ~16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~78 ~0 ~32 run scoreboard players set #ready oa.map2 0
execute unless loaded ~80 ~0 ~-2 run scoreboard players set #ready oa.map2 0
execute unless loaded ~80 ~0 ~0 run scoreboard players set #ready oa.map2 0
execute unless loaded ~80 ~0 ~16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~80 ~0 ~32 run scoreboard players set #ready oa.map2 0
execute unless loaded ~96 ~0 ~-2 run scoreboard players set #ready oa.map2 0
execute unless loaded ~96 ~0 ~0 run scoreboard players set #ready oa.map2 0
execute unless loaded ~96 ~0 ~16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~96 ~0 ~32 run scoreboard players set #ready oa.map2 0
execute unless loaded ~112 ~0 ~-2 run scoreboard players set #ready oa.map2 0
execute unless loaded ~112 ~0 ~0 run scoreboard players set #ready oa.map2 0
execute unless loaded ~112 ~0 ~16 run scoreboard players set #ready oa.map2 0
execute unless loaded ~112 ~0 ~32 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 2t replace
function oa:map/internal/tiles/apply/57
