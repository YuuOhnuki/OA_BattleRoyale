execute if score #h82_0 oa.map2 matches 0 run forceload remove ~-122 ~118
execute if score #h82_1 oa.map2 matches 0 run forceload remove ~-122 ~128
execute if score #h82_2 oa.map2 matches 0 run forceload remove ~-122 ~144
execute if score #h82_3 oa.map2 matches 0 run forceload remove ~-112 ~118
execute if score #h82_4 oa.map2 matches 0 run forceload remove ~-112 ~128
execute if score #h82_5 oa.map2 matches 0 run forceload remove ~-112 ~144
execute if score #h82_6 oa.map2 matches 0 run forceload remove ~-96 ~118
execute if score #h82_7 oa.map2 matches 0 run forceload remove ~-96 ~128
execute if score #h82_8 oa.map2 matches 0 run forceload remove ~-96 ~144
execute if score #rel_all oa.map2 matches 1 if score #h83_0 oa.map2 matches 0 run forceload remove ~-82 ~118
execute if score #rel_all oa.map2 matches 1 if score #h83_1 oa.map2 matches 0 run forceload remove ~-82 ~128
execute if score #rel_all oa.map2 matches 1 if score #h83_2 oa.map2 matches 0 run forceload remove ~-82 ~144
execute if score #rel_all oa.map2 matches 1 if score #h83_3 oa.map2 matches 0 run forceload remove ~-80 ~118
execute if score #rel_all oa.map2 matches 1 if score #h83_4 oa.map2 matches 0 run forceload remove ~-80 ~128
execute if score #rel_all oa.map2 matches 1 if score #h83_5 oa.map2 matches 0 run forceload remove ~-80 ~144
execute if score #rel_all oa.map2 matches 1 if score #h83_6 oa.map2 matches 0 run forceload remove ~-64 ~118
execute if score #rel_all oa.map2 matches 1 if score #h83_7 oa.map2 matches 0 run forceload remove ~-64 ~128
execute if score #rel_all oa.map2 matches 1 if score #h83_8 oa.map2 matches 0 run forceload remove ~-64 ~144
execute if score #rel_all oa.map2 matches 1 if score #h83_9 oa.map2 matches 0 run forceload remove ~-48 ~118
execute if score #rel_all oa.map2 matches 1 if score #h83_10 oa.map2 matches 0 run forceload remove ~-48 ~128
execute if score #rel_all oa.map2 matches 1 if score #h83_11 oa.map2 matches 0 run forceload remove ~-48 ~144
data modify storage oa_map2:job holding set value 0b
