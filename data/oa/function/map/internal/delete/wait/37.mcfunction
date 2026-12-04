scoreboard players add #delete_wait oa.map2 1
scoreboard players set #ready oa.map2 1
execute unless loaded ~78 ~0 ~-82 run scoreboard players set #ready oa.map2 0
execute unless loaded ~78 ~0 ~-80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~78 ~0 ~-64 run scoreboard players set #ready oa.map2 0
execute unless loaded ~78 ~0 ~-48 run scoreboard players set #ready oa.map2 0
execute unless loaded ~80 ~0 ~-82 run scoreboard players set #ready oa.map2 0
execute unless loaded ~80 ~0 ~-80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~80 ~0 ~-64 run scoreboard players set #ready oa.map2 0
execute unless loaded ~80 ~0 ~-48 run scoreboard players set #ready oa.map2 0
execute unless loaded ~96 ~0 ~-82 run scoreboard players set #ready oa.map2 0
execute unless loaded ~96 ~0 ~-80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~96 ~0 ~-64 run scoreboard players set #ready oa.map2 0
execute unless loaded ~96 ~0 ~-48 run scoreboard players set #ready oa.map2 0
execute unless loaded ~112 ~0 ~-82 run scoreboard players set #ready oa.map2 0
execute unless loaded ~112 ~0 ~-80 run scoreboard players set #ready oa.map2 0
execute unless loaded ~112 ~0 ~-64 run scoreboard players set #ready oa.map2 0
execute unless loaded ~112 ~0 ~-48 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 if score #delete_wait oa.map2 matches 300.. run return run function oa:map/internal/delete/failed
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/delete/wait 2t replace
function oa:map/internal/delete/apply/37
