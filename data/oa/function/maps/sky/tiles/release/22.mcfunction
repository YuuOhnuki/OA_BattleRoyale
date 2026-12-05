execute if score #h22_0 oa.map2 matches 0 run forceload remove ~-122 ~-122
execute if score #h22_1 oa.map2 matches 0 run forceload remove ~-122 ~-112
execute if score #h22_2 oa.map2 matches 0 run forceload remove ~-122 ~-96
execute if score #h22_3 oa.map2 matches 0 run forceload remove ~-112 ~-122
execute if score #h22_4 oa.map2 matches 0 run forceload remove ~-112 ~-112
execute if score #h22_5 oa.map2 matches 0 run forceload remove ~-112 ~-96
execute if score #h22_6 oa.map2 matches 0 run forceload remove ~-96 ~-122
execute if score #h22_7 oa.map2 matches 0 run forceload remove ~-96 ~-112
execute if score #h22_8 oa.map2 matches 0 run forceload remove ~-96 ~-96
execute if score #rel_all oa.map2 matches 1 if score #h23_0 oa.map2 matches 0 run forceload remove ~-82 ~-122
execute if score #rel_all oa.map2 matches 1 if score #h23_1 oa.map2 matches 0 run forceload remove ~-82 ~-112
execute if score #rel_all oa.map2 matches 1 if score #h23_2 oa.map2 matches 0 run forceload remove ~-82 ~-96
execute if score #rel_all oa.map2 matches 1 if score #h23_3 oa.map2 matches 0 run forceload remove ~-80 ~-122
execute if score #rel_all oa.map2 matches 1 if score #h23_4 oa.map2 matches 0 run forceload remove ~-80 ~-112
execute if score #rel_all oa.map2 matches 1 if score #h23_5 oa.map2 matches 0 run forceload remove ~-80 ~-96
execute if score #rel_all oa.map2 matches 1 if score #h23_6 oa.map2 matches 0 run forceload remove ~-64 ~-122
execute if score #rel_all oa.map2 matches 1 if score #h23_7 oa.map2 matches 0 run forceload remove ~-64 ~-112
execute if score #rel_all oa.map2 matches 1 if score #h23_8 oa.map2 matches 0 run forceload remove ~-64 ~-96
execute if score #rel_all oa.map2 matches 1 if score #h23_9 oa.map2 matches 0 run forceload remove ~-48 ~-122
execute if score #rel_all oa.map2 matches 1 if score #h23_10 oa.map2 matches 0 run forceload remove ~-48 ~-112
execute if score #rel_all oa.map2 matches 1 if score #h23_11 oa.map2 matches 0 run forceload remove ~-48 ~-96
data modify storage oa_map2:job holding set value 0b
