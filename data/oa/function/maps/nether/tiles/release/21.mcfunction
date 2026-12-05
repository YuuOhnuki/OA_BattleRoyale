execute if score #h21_0 oa.map2 matches 0 run forceload remove ~-162 ~-122
execute if score #h21_1 oa.map2 matches 0 run forceload remove ~-162 ~-112
execute if score #h21_2 oa.map2 matches 0 run forceload remove ~-162 ~-96
execute if score #h21_3 oa.map2 matches 0 run forceload remove ~-160 ~-122
execute if score #h21_4 oa.map2 matches 0 run forceload remove ~-160 ~-112
execute if score #h21_5 oa.map2 matches 0 run forceload remove ~-160 ~-96
execute if score #h21_6 oa.map2 matches 0 run forceload remove ~-144 ~-122
execute if score #h21_7 oa.map2 matches 0 run forceload remove ~-144 ~-112
execute if score #h21_8 oa.map2 matches 0 run forceload remove ~-144 ~-96
execute if score #h21_9 oa.map2 matches 0 run forceload remove ~-128 ~-122
execute if score #h21_10 oa.map2 matches 0 run forceload remove ~-128 ~-112
execute if score #h21_11 oa.map2 matches 0 run forceload remove ~-128 ~-96
execute if score #rel_all oa.map2 matches 1 if score #h22_0 oa.map2 matches 0 run forceload remove ~-122 ~-122
execute if score #rel_all oa.map2 matches 1 if score #h22_1 oa.map2 matches 0 run forceload remove ~-122 ~-112
execute if score #rel_all oa.map2 matches 1 if score #h22_2 oa.map2 matches 0 run forceload remove ~-122 ~-96
execute if score #rel_all oa.map2 matches 1 if score #h22_3 oa.map2 matches 0 run forceload remove ~-112 ~-122
execute if score #rel_all oa.map2 matches 1 if score #h22_4 oa.map2 matches 0 run forceload remove ~-112 ~-112
execute if score #rel_all oa.map2 matches 1 if score #h22_5 oa.map2 matches 0 run forceload remove ~-112 ~-96
execute if score #rel_all oa.map2 matches 1 if score #h22_6 oa.map2 matches 0 run forceload remove ~-96 ~-122
execute if score #rel_all oa.map2 matches 1 if score #h22_7 oa.map2 matches 0 run forceload remove ~-96 ~-112
execute if score #rel_all oa.map2 matches 1 if score #h22_8 oa.map2 matches 0 run forceload remove ~-96 ~-96
data modify storage oa_map2:job holding set value 0b
