execute if score #h63_0 oa.map2 matches 0 run forceload remove ~-82 ~38
execute if score #h63_1 oa.map2 matches 0 run forceload remove ~-82 ~48
execute if score #h63_2 oa.map2 matches 0 run forceload remove ~-82 ~64
execute if score #h63_3 oa.map2 matches 0 run forceload remove ~-80 ~38
execute if score #h63_4 oa.map2 matches 0 run forceload remove ~-80 ~48
execute if score #h63_5 oa.map2 matches 0 run forceload remove ~-80 ~64
execute if score #h63_6 oa.map2 matches 0 run forceload remove ~-64 ~38
execute if score #h63_7 oa.map2 matches 0 run forceload remove ~-64 ~48
execute if score #h63_8 oa.map2 matches 0 run forceload remove ~-64 ~64
execute if score #h63_9 oa.map2 matches 0 run forceload remove ~-48 ~38
execute if score #h63_10 oa.map2 matches 0 run forceload remove ~-48 ~48
execute if score #h63_11 oa.map2 matches 0 run forceload remove ~-48 ~64
execute if score #rel_all oa.map2 matches 1 if score #h64_0 oa.map2 matches 0 run forceload remove ~-42 ~38
execute if score #rel_all oa.map2 matches 1 if score #h64_1 oa.map2 matches 0 run forceload remove ~-42 ~48
execute if score #rel_all oa.map2 matches 1 if score #h64_2 oa.map2 matches 0 run forceload remove ~-42 ~64
execute if score #rel_all oa.map2 matches 1 if score #h64_3 oa.map2 matches 0 run forceload remove ~-32 ~38
execute if score #rel_all oa.map2 matches 1 if score #h64_4 oa.map2 matches 0 run forceload remove ~-32 ~48
execute if score #rel_all oa.map2 matches 1 if score #h64_5 oa.map2 matches 0 run forceload remove ~-32 ~64
execute if score #rel_all oa.map2 matches 1 if score #h64_6 oa.map2 matches 0 run forceload remove ~-16 ~38
execute if score #rel_all oa.map2 matches 1 if score #h64_7 oa.map2 matches 0 run forceload remove ~-16 ~48
execute if score #rel_all oa.map2 matches 1 if score #h64_8 oa.map2 matches 0 run forceload remove ~-16 ~64
data modify storage oa_map2:job holding set value 0b
