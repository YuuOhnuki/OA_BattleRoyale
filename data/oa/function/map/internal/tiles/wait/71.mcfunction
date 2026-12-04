scoreboard players set #ready oa.map2 1
execute unless loaded ~-162 ~0 ~78 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-162 ~0 ~80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-162 ~0 ~96 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-162 ~0 ~112 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-160 ~0 ~78 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-160 ~0 ~80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-160 ~0 ~96 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-160 ~0 ~112 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-144 ~0 ~78 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-144 ~0 ~80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-144 ~0 ~96 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-144 ~0 ~112 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-128 ~0 ~78 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-128 ~0 ~80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-128 ~0 ~96 run scoreboard players set #ready oa.map2 0
execute unless loaded ~-128 ~0 ~112 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 2t replace
function oa:map/internal/tiles/apply/71
