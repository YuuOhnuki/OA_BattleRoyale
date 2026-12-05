execute if score #h64_0 oa.map2 matches 0 run forceload remove ~-42 ~38
execute if score #h64_1 oa.map2 matches 0 run forceload remove ~-42 ~48
execute if score #h64_2 oa.map2 matches 0 run forceload remove ~-42 ~64
execute if score #h64_3 oa.map2 matches 0 run forceload remove ~-32 ~38
execute if score #h64_4 oa.map2 matches 0 run forceload remove ~-32 ~48
execute if score #h64_5 oa.map2 matches 0 run forceload remove ~-32 ~64
execute if score #h64_6 oa.map2 matches 0 run forceload remove ~-16 ~38
execute if score #h64_7 oa.map2 matches 0 run forceload remove ~-16 ~48
execute if score #h64_8 oa.map2 matches 0 run forceload remove ~-16 ~64
execute if score #rel_all oa.map2 matches 1 if score #h65_0 oa.map2 matches 0 run forceload remove ~-2 ~38
execute if score #rel_all oa.map2 matches 1 if score #h65_1 oa.map2 matches 0 run forceload remove ~-2 ~48
execute if score #rel_all oa.map2 matches 1 if score #h65_2 oa.map2 matches 0 run forceload remove ~-2 ~64
execute if score #rel_all oa.map2 matches 1 if score #h65_3 oa.map2 matches 0 run forceload remove ~0 ~38
execute if score #rel_all oa.map2 matches 1 if score #h65_4 oa.map2 matches 0 run forceload remove ~0 ~48
execute if score #rel_all oa.map2 matches 1 if score #h65_5 oa.map2 matches 0 run forceload remove ~0 ~64
execute if score #rel_all oa.map2 matches 1 if score #h65_6 oa.map2 matches 0 run forceload remove ~16 ~38
execute if score #rel_all oa.map2 matches 1 if score #h65_7 oa.map2 matches 0 run forceload remove ~16 ~48
execute if score #rel_all oa.map2 matches 1 if score #h65_8 oa.map2 matches 0 run forceload remove ~16 ~64
execute if score #rel_all oa.map2 matches 1 if score #h65_9 oa.map2 matches 0 run forceload remove ~32 ~38
execute if score #rel_all oa.map2 matches 1 if score #h65_10 oa.map2 matches 0 run forceload remove ~32 ~48
execute if score #rel_all oa.map2 matches 1 if score #h65_11 oa.map2 matches 0 run forceload remove ~32 ~64
data modify storage oa_map2:job holding set value 0b
