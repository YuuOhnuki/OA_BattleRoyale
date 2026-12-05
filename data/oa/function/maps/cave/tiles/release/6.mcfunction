execute if score #h6_0 oa.map2 matches 0 run forceload remove ~38 ~-202
execute if score #h6_1 oa.map2 matches 0 run forceload remove ~38 ~-192
execute if score #h6_2 oa.map2 matches 0 run forceload remove ~38 ~-176
execute if score #h6_3 oa.map2 matches 0 run forceload remove ~48 ~-202
execute if score #h6_4 oa.map2 matches 0 run forceload remove ~48 ~-192
execute if score #h6_5 oa.map2 matches 0 run forceload remove ~48 ~-176
execute if score #h6_6 oa.map2 matches 0 run forceload remove ~64 ~-202
execute if score #h6_7 oa.map2 matches 0 run forceload remove ~64 ~-192
execute if score #h6_8 oa.map2 matches 0 run forceload remove ~64 ~-176
execute if score #rel_all oa.map2 matches 1 if score #h7_0 oa.map2 matches 0 run forceload remove ~78 ~-202
execute if score #rel_all oa.map2 matches 1 if score #h7_1 oa.map2 matches 0 run forceload remove ~78 ~-192
execute if score #rel_all oa.map2 matches 1 if score #h7_2 oa.map2 matches 0 run forceload remove ~78 ~-176
execute if score #rel_all oa.map2 matches 1 if score #h7_3 oa.map2 matches 0 run forceload remove ~80 ~-202
execute if score #rel_all oa.map2 matches 1 if score #h7_4 oa.map2 matches 0 run forceload remove ~80 ~-192
execute if score #rel_all oa.map2 matches 1 if score #h7_5 oa.map2 matches 0 run forceload remove ~80 ~-176
execute if score #rel_all oa.map2 matches 1 if score #h7_6 oa.map2 matches 0 run forceload remove ~96 ~-202
execute if score #rel_all oa.map2 matches 1 if score #h7_7 oa.map2 matches 0 run forceload remove ~96 ~-192
execute if score #rel_all oa.map2 matches 1 if score #h7_8 oa.map2 matches 0 run forceload remove ~96 ~-176
execute if score #rel_all oa.map2 matches 1 if score #h7_9 oa.map2 matches 0 run forceload remove ~112 ~-202
execute if score #rel_all oa.map2 matches 1 if score #h7_10 oa.map2 matches 0 run forceload remove ~112 ~-192
execute if score #rel_all oa.map2 matches 1 if score #h7_11 oa.map2 matches 0 run forceload remove ~112 ~-176
data modify storage oa_map2:job holding set value 0b
