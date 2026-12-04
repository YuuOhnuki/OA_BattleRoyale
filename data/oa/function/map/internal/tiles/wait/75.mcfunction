scoreboard players set #ready oa.map2 1
execute unless loaded ~-2 ~0 ~78 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-2 ~0 ~80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-2 ~0 ~96 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-2 ~0 ~112 run scoreboard players set #ready oa.map2 0
execute unless loaded ~0 ~0 ~78 run scoreboard players set #ready oa.map2 0
execute unless loaded ~0 ~0 ~80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~0 ~0 ~96 run scoreboard players set #ready oa.map2 0
execute unless loaded ~0 ~0 ~112 run scoreboard players set #ready oa.map2 0
execute unless loaded ~16 ~0 ~78 run scoreboard players set #ready oa.map2 0
execute unless loaded ~16 ~0 ~80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~16 ~0 ~96 run scoreboard players set #ready oa.map2 0
execute unless loaded ~16 ~0 ~112 run scoreboard players set #ready oa.map2 0
execute unless loaded ~32 ~0 ~78 run scoreboard players set #ready oa.map2 0
execute unless loaded ~32 ~0 ~80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~32 ~0 ~96 run scoreboard players set #ready oa.map2 0
execute unless loaded ~32 ~0 ~112 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 2t replace
function oa:map/internal/tiles/apply/75
