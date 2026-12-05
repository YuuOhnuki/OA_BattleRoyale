execute if score #h83_0 oa.map2 matches 0 run forceload remove ~-82 ~118
execute if score #h83_1 oa.map2 matches 0 run forceload remove ~-82 ~128
execute if score #h83_2 oa.map2 matches 0 run forceload remove ~-82 ~144
execute if score #h83_3 oa.map2 matches 0 run forceload remove ~-80 ~118
execute if score #h83_4 oa.map2 matches 0 run forceload remove ~-80 ~128
execute if score #h83_5 oa.map2 matches 0 run forceload remove ~-80 ~144
execute if score #h83_6 oa.map2 matches 0 run forceload remove ~-64 ~118
execute if score #h83_7 oa.map2 matches 0 run forceload remove ~-64 ~128
execute if score #h83_8 oa.map2 matches 0 run forceload remove ~-64 ~144
execute if score #h83_9 oa.map2 matches 0 run forceload remove ~-48 ~118
execute if score #h83_10 oa.map2 matches 0 run forceload remove ~-48 ~128
execute if score #h83_11 oa.map2 matches 0 run forceload remove ~-48 ~144
execute if score #rel_all oa.map2 matches 1 if score #h84_0 oa.map2 matches 0 run forceload remove ~-42 ~118
execute if score #rel_all oa.map2 matches 1 if score #h84_1 oa.map2 matches 0 run forceload remove ~-42 ~128
execute if score #rel_all oa.map2 matches 1 if score #h84_2 oa.map2 matches 0 run forceload remove ~-42 ~144
execute if score #rel_all oa.map2 matches 1 if score #h84_3 oa.map2 matches 0 run forceload remove ~-32 ~118
execute if score #rel_all oa.map2 matches 1 if score #h84_4 oa.map2 matches 0 run forceload remove ~-32 ~128
execute if score #rel_all oa.map2 matches 1 if score #h84_5 oa.map2 matches 0 run forceload remove ~-32 ~144
execute if score #rel_all oa.map2 matches 1 if score #h84_6 oa.map2 matches 0 run forceload remove ~-16 ~118
execute if score #rel_all oa.map2 matches 1 if score #h84_7 oa.map2 matches 0 run forceload remove ~-16 ~128
execute if score #rel_all oa.map2 matches 1 if score #h84_8 oa.map2 matches 0 run forceload remove ~-16 ~144
data modify storage oa_map2:job holding set value 0b
