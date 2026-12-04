scoreboard players set #ready oa.map2 1
execute unless loaded ~78 ~0 ~78 run scoreboard players set #ready oa.map2 0
execute unless loaded ~78 ~0 ~80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~78 ~0 ~96 run scoreboard players set #ready oa.map2 0
execute unless loaded ~78 ~0 ~112 run scoreboard players set #ready oa.map2 0
execute unless loaded ~80 ~0 ~78 run scoreboard players set #ready oa.map2 0
execute unless loaded ~80 ~0 ~80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~80 ~0 ~96 run scoreboard players set #ready oa.map2 0
execute unless loaded ~80 ~0 ~112 run scoreboard players set #ready oa.map2 0
execute unless loaded ~96 ~0 ~78 run scoreboard players set #ready oa.map2 0
execute unless loaded ~96 ~0 ~80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~96 ~0 ~96 run scoreboard players set #ready oa.map2 0
execute unless loaded ~96 ~0 ~112 run scoreboard players set #ready oa.map2 0
execute unless loaded ~112 ~0 ~78 run scoreboard players set #ready oa.map2 0
execute unless loaded ~112 ~0 ~80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~112 ~0 ~96 run scoreboard players set #ready oa.map2 0
execute unless loaded ~112 ~0 ~112 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 2t replace
function oa:map/internal/tiles/apply/77
