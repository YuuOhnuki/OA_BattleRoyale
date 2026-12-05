execute if score #h24_0 oa.map2 matches 0 run forceload remove ~-42 ~-122
execute if score #h24_1 oa.map2 matches 0 run forceload remove ~-42 ~-112
execute if score #h24_2 oa.map2 matches 0 run forceload remove ~-42 ~-96
execute if score #h24_3 oa.map2 matches 0 run forceload remove ~-32 ~-122
execute if score #h24_4 oa.map2 matches 0 run forceload remove ~-32 ~-112
execute if score #h24_5 oa.map2 matches 0 run forceload remove ~-32 ~-96
execute if score #h24_6 oa.map2 matches 0 run forceload remove ~-16 ~-122
execute if score #h24_7 oa.map2 matches 0 run forceload remove ~-16 ~-112
execute if score #h24_8 oa.map2 matches 0 run forceload remove ~-16 ~-96
execute if score #rel_all oa.map2 matches 1 if score #h25_0 oa.map2 matches 0 run forceload remove ~-2 ~-122
execute if score #rel_all oa.map2 matches 1 if score #h25_1 oa.map2 matches 0 run forceload remove ~-2 ~-112
execute if score #rel_all oa.map2 matches 1 if score #h25_2 oa.map2 matches 0 run forceload remove ~-2 ~-96
execute if score #rel_all oa.map2 matches 1 if score #h25_3 oa.map2 matches 0 run forceload remove ~0 ~-122
execute if score #rel_all oa.map2 matches 1 if score #h25_4 oa.map2 matches 0 run forceload remove ~0 ~-112
execute if score #rel_all oa.map2 matches 1 if score #h25_5 oa.map2 matches 0 run forceload remove ~0 ~-96
execute if score #rel_all oa.map2 matches 1 if score #h25_6 oa.map2 matches 0 run forceload remove ~16 ~-122
execute if score #rel_all oa.map2 matches 1 if score #h25_7 oa.map2 matches 0 run forceload remove ~16 ~-112
execute if score #rel_all oa.map2 matches 1 if score #h25_8 oa.map2 matches 0 run forceload remove ~16 ~-96
execute if score #rel_all oa.map2 matches 1 if score #h25_9 oa.map2 matches 0 run forceload remove ~32 ~-122
execute if score #rel_all oa.map2 matches 1 if score #h25_10 oa.map2 matches 0 run forceload remove ~32 ~-112
execute if score #rel_all oa.map2 matches 1 if score #h25_11 oa.map2 matches 0 run forceload remove ~32 ~-96
data modify storage oa_map2:job holding set value 0b
