execute if score #h5_0 oa.map2 matches 0 run forceload remove ~-2 ~-202
execute if score #h5_1 oa.map2 matches 0 run forceload remove ~-2 ~-192
execute if score #h5_2 oa.map2 matches 0 run forceload remove ~-2 ~-176
execute if score #h5_3 oa.map2 matches 0 run forceload remove ~0 ~-202
execute if score #h5_4 oa.map2 matches 0 run forceload remove ~0 ~-192
execute if score #h5_5 oa.map2 matches 0 run forceload remove ~0 ~-176
execute if score #h5_6 oa.map2 matches 0 run forceload remove ~16 ~-202
execute if score #h5_7 oa.map2 matches 0 run forceload remove ~16 ~-192
execute if score #h5_8 oa.map2 matches 0 run forceload remove ~16 ~-176
execute if score #h5_9 oa.map2 matches 0 run forceload remove ~32 ~-202
execute if score #h5_10 oa.map2 matches 0 run forceload remove ~32 ~-192
execute if score #h5_11 oa.map2 matches 0 run forceload remove ~32 ~-176
execute if score #rel_all oa.map2 matches 1 if score #h6_0 oa.map2 matches 0 run forceload remove ~38 ~-202
execute if score #rel_all oa.map2 matches 1 if score #h6_1 oa.map2 matches 0 run forceload remove ~38 ~-192
execute if score #rel_all oa.map2 matches 1 if score #h6_2 oa.map2 matches 0 run forceload remove ~38 ~-176
execute if score #rel_all oa.map2 matches 1 if score #h6_3 oa.map2 matches 0 run forceload remove ~48 ~-202
execute if score #rel_all oa.map2 matches 1 if score #h6_4 oa.map2 matches 0 run forceload remove ~48 ~-192
execute if score #rel_all oa.map2 matches 1 if score #h6_5 oa.map2 matches 0 run forceload remove ~48 ~-176
execute if score #rel_all oa.map2 matches 1 if score #h6_6 oa.map2 matches 0 run forceload remove ~64 ~-202
execute if score #rel_all oa.map2 matches 1 if score #h6_7 oa.map2 matches 0 run forceload remove ~64 ~-192
execute if score #rel_all oa.map2 matches 1 if score #h6_8 oa.map2 matches 0 run forceload remove ~64 ~-176
data modify storage oa_map2:job holding set value 0b
