execute if score #h84_0 oa.map2 matches 0 run forceload remove ~-42 ~118
execute if score #h84_1 oa.map2 matches 0 run forceload remove ~-42 ~128
execute if score #h84_2 oa.map2 matches 0 run forceload remove ~-42 ~144
execute if score #h84_3 oa.map2 matches 0 run forceload remove ~-32 ~118
execute if score #h84_4 oa.map2 matches 0 run forceload remove ~-32 ~128
execute if score #h84_5 oa.map2 matches 0 run forceload remove ~-32 ~144
execute if score #h84_6 oa.map2 matches 0 run forceload remove ~-16 ~118
execute if score #h84_7 oa.map2 matches 0 run forceload remove ~-16 ~128
execute if score #h84_8 oa.map2 matches 0 run forceload remove ~-16 ~144
execute if score #rel_all oa.map2 matches 1 if score #h85_0 oa.map2 matches 0 run forceload remove ~-2 ~118
execute if score #rel_all oa.map2 matches 1 if score #h85_1 oa.map2 matches 0 run forceload remove ~-2 ~128
execute if score #rel_all oa.map2 matches 1 if score #h85_2 oa.map2 matches 0 run forceload remove ~-2 ~144
execute if score #rel_all oa.map2 matches 1 if score #h85_3 oa.map2 matches 0 run forceload remove ~0 ~118
execute if score #rel_all oa.map2 matches 1 if score #h85_4 oa.map2 matches 0 run forceload remove ~0 ~128
execute if score #rel_all oa.map2 matches 1 if score #h85_5 oa.map2 matches 0 run forceload remove ~0 ~144
execute if score #rel_all oa.map2 matches 1 if score #h85_6 oa.map2 matches 0 run forceload remove ~16 ~118
execute if score #rel_all oa.map2 matches 1 if score #h85_7 oa.map2 matches 0 run forceload remove ~16 ~128
execute if score #rel_all oa.map2 matches 1 if score #h85_8 oa.map2 matches 0 run forceload remove ~16 ~144
execute if score #rel_all oa.map2 matches 1 if score #h85_9 oa.map2 matches 0 run forceload remove ~32 ~118
execute if score #rel_all oa.map2 matches 1 if score #h85_10 oa.map2 matches 0 run forceload remove ~32 ~128
execute if score #rel_all oa.map2 matches 1 if score #h85_11 oa.map2 matches 0 run forceload remove ~32 ~144
data modify storage oa_map2:job holding set value 0b
