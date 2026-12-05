execute if score #h4_0 oa.map2 matches 0 run forceload remove ~-42 ~-202
execute if score #h4_1 oa.map2 matches 0 run forceload remove ~-42 ~-192
execute if score #h4_2 oa.map2 matches 0 run forceload remove ~-42 ~-176
execute if score #h4_3 oa.map2 matches 0 run forceload remove ~-32 ~-202
execute if score #h4_4 oa.map2 matches 0 run forceload remove ~-32 ~-192
execute if score #h4_5 oa.map2 matches 0 run forceload remove ~-32 ~-176
execute if score #h4_6 oa.map2 matches 0 run forceload remove ~-16 ~-202
execute if score #h4_7 oa.map2 matches 0 run forceload remove ~-16 ~-192
execute if score #h4_8 oa.map2 matches 0 run forceload remove ~-16 ~-176
execute if score #rel_all oa.map2 matches 1 if score #h5_0 oa.map2 matches 0 run forceload remove ~-2 ~-202
execute if score #rel_all oa.map2 matches 1 if score #h5_1 oa.map2 matches 0 run forceload remove ~-2 ~-192
execute if score #rel_all oa.map2 matches 1 if score #h5_2 oa.map2 matches 0 run forceload remove ~-2 ~-176
execute if score #rel_all oa.map2 matches 1 if score #h5_3 oa.map2 matches 0 run forceload remove ~0 ~-202
execute if score #rel_all oa.map2 matches 1 if score #h5_4 oa.map2 matches 0 run forceload remove ~0 ~-192
execute if score #rel_all oa.map2 matches 1 if score #h5_5 oa.map2 matches 0 run forceload remove ~0 ~-176
execute if score #rel_all oa.map2 matches 1 if score #h5_6 oa.map2 matches 0 run forceload remove ~16 ~-202
execute if score #rel_all oa.map2 matches 1 if score #h5_7 oa.map2 matches 0 run forceload remove ~16 ~-192
execute if score #rel_all oa.map2 matches 1 if score #h5_8 oa.map2 matches 0 run forceload remove ~16 ~-176
execute if score #rel_all oa.map2 matches 1 if score #h5_9 oa.map2 matches 0 run forceload remove ~32 ~-202
execute if score #rel_all oa.map2 matches 1 if score #h5_10 oa.map2 matches 0 run forceload remove ~32 ~-192
execute if score #rel_all oa.map2 matches 1 if score #h5_11 oa.map2 matches 0 run forceload remove ~32 ~-176
data modify storage oa_map2:job holding set value 0b
