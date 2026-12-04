scoreboard players set #ready oa.map2 1
execute unless loaded ~38 ~0 ~158 run scoreboard players set #ready oa.map2 0
execute unless loaded ~38 ~0 ~160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~38 ~0 ~176 run scoreboard players set #ready oa.map2 0
execute unless loaded ~38 ~0 ~192 run scoreboard players set #ready oa.map2 0
execute unless loaded ~48 ~0 ~158 run scoreboard players set #ready oa.map2 0
execute unless loaded ~48 ~0 ~160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~48 ~0 ~176 run scoreboard players set #ready oa.map2 0
execute unless loaded ~48 ~0 ~192 run scoreboard players set #ready oa.map2 0
execute unless loaded ~64 ~0 ~158 run scoreboard players set #ready oa.map2 0
execute unless loaded ~64 ~0 ~160 run scoreboard players set #ready oa.map2 0
execute unless loaded ~64 ~0 ~176 run scoreboard players set #ready oa.map2 0
execute unless loaded ~64 ~0 ~192 run scoreboard players set #ready oa.map2 0
execute if score #ready oa.map2 matches 0 run return run schedule function oa:map/internal/job/wait 2t replace
function oa:map/internal/tiles/apply/96
