execute if score #h0_0 oa.map2 matches 0 run forceload remove ~-202 ~-202
execute if score #h0_1 oa.map2 matches 0 run forceload remove ~-202 ~-192
execute if score #h0_2 oa.map2 matches 0 run forceload remove ~-202 ~-176
execute if score #h0_3 oa.map2 matches 0 run forceload remove ~-192 ~-202
execute if score #h0_4 oa.map2 matches 0 run forceload remove ~-192 ~-192
execute if score #h0_5 oa.map2 matches 0 run forceload remove ~-192 ~-176
execute if score #h0_6 oa.map2 matches 0 run forceload remove ~-176 ~-202
execute if score #h0_7 oa.map2 matches 0 run forceload remove ~-176 ~-192
execute if score #h0_8 oa.map2 matches 0 run forceload remove ~-176 ~-176
execute if score #rel_all oa.map2 matches 1 if score #h1_0 oa.map2 matches 0 run forceload remove ~-162 ~-202
execute if score #rel_all oa.map2 matches 1 if score #h1_1 oa.map2 matches 0 run forceload remove ~-162 ~-192
execute if score #rel_all oa.map2 matches 1 if score #h1_2 oa.map2 matches 0 run forceload remove ~-162 ~-176
execute if score #rel_all oa.map2 matches 1 if score #h1_3 oa.map2 matches 0 run forceload remove ~-160 ~-202
execute if score #rel_all oa.map2 matches 1 if score #h1_4 oa.map2 matches 0 run forceload remove ~-160 ~-192
execute if score #rel_all oa.map2 matches 1 if score #h1_5 oa.map2 matches 0 run forceload remove ~-160 ~-176
execute if score #rel_all oa.map2 matches 1 if score #h1_6 oa.map2 matches 0 run forceload remove ~-144 ~-202
execute if score #rel_all oa.map2 matches 1 if score #h1_7 oa.map2 matches 0 run forceload remove ~-144 ~-192
execute if score #rel_all oa.map2 matches 1 if score #h1_8 oa.map2 matches 0 run forceload remove ~-144 ~-176
execute if score #rel_all oa.map2 matches 1 if score #h1_9 oa.map2 matches 0 run forceload remove ~-128 ~-202
execute if score #rel_all oa.map2 matches 1 if score #h1_10 oa.map2 matches 0 run forceload remove ~-128 ~-192
execute if score #rel_all oa.map2 matches 1 if score #h1_11 oa.map2 matches 0 run forceload remove ~-128 ~-176
data modify storage oa_map2:job holding set value 0b
