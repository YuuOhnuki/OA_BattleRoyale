execute if score #h45_0 oa.map2 matches 0 run forceload remove ~-2 ~-42
execute if score #h45_1 oa.map2 matches 0 run forceload remove ~-2 ~-32
execute if score #h45_2 oa.map2 matches 0 run forceload remove ~-2 ~-16
execute if score #h45_3 oa.map2 matches 0 run forceload remove ~0 ~-42
execute if score #h45_4 oa.map2 matches 0 run forceload remove ~0 ~-32
execute if score #h45_5 oa.map2 matches 0 run forceload remove ~0 ~-16
execute if score #h45_6 oa.map2 matches 0 run forceload remove ~16 ~-42
execute if score #h45_7 oa.map2 matches 0 run forceload remove ~16 ~-32
execute if score #h45_8 oa.map2 matches 0 run forceload remove ~16 ~-16
execute if score #h45_9 oa.map2 matches 0 run forceload remove ~32 ~-42
execute if score #h45_10 oa.map2 matches 0 run forceload remove ~32 ~-32
execute if score #h45_11 oa.map2 matches 0 run forceload remove ~32 ~-16
execute if score #rel_all oa.map2 matches 1 if score #h46_0 oa.map2 matches 0 run forceload remove ~38 ~-42
execute if score #rel_all oa.map2 matches 1 if score #h46_1 oa.map2 matches 0 run forceload remove ~38 ~-32
execute if score #rel_all oa.map2 matches 1 if score #h46_2 oa.map2 matches 0 run forceload remove ~38 ~-16
execute if score #rel_all oa.map2 matches 1 if score #h46_3 oa.map2 matches 0 run forceload remove ~48 ~-42
execute if score #rel_all oa.map2 matches 1 if score #h46_4 oa.map2 matches 0 run forceload remove ~48 ~-32
execute if score #rel_all oa.map2 matches 1 if score #h46_5 oa.map2 matches 0 run forceload remove ~48 ~-16
execute if score #rel_all oa.map2 matches 1 if score #h46_6 oa.map2 matches 0 run forceload remove ~64 ~-42
execute if score #rel_all oa.map2 matches 1 if score #h46_7 oa.map2 matches 0 run forceload remove ~64 ~-32
execute if score #rel_all oa.map2 matches 1 if score #h46_8 oa.map2 matches 0 run forceload remove ~64 ~-16
data modify storage oa_map2:job holding set value 0b
