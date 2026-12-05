execute if score #h26_0 oa.map2 matches 0 run forceload remove ~38 ~-122
execute if score #h26_1 oa.map2 matches 0 run forceload remove ~38 ~-112
execute if score #h26_2 oa.map2 matches 0 run forceload remove ~38 ~-96
execute if score #h26_3 oa.map2 matches 0 run forceload remove ~48 ~-122
execute if score #h26_4 oa.map2 matches 0 run forceload remove ~48 ~-112
execute if score #h26_5 oa.map2 matches 0 run forceload remove ~48 ~-96
execute if score #h26_6 oa.map2 matches 0 run forceload remove ~64 ~-122
execute if score #h26_7 oa.map2 matches 0 run forceload remove ~64 ~-112
execute if score #h26_8 oa.map2 matches 0 run forceload remove ~64 ~-96
execute if score #rel_all oa.map2 matches 1 if score #h27_0 oa.map2 matches 0 run forceload remove ~78 ~-122
execute if score #rel_all oa.map2 matches 1 if score #h27_1 oa.map2 matches 0 run forceload remove ~78 ~-112
execute if score #rel_all oa.map2 matches 1 if score #h27_2 oa.map2 matches 0 run forceload remove ~78 ~-96
execute if score #rel_all oa.map2 matches 1 if score #h27_3 oa.map2 matches 0 run forceload remove ~80 ~-122
execute if score #rel_all oa.map2 matches 1 if score #h27_4 oa.map2 matches 0 run forceload remove ~80 ~-112
execute if score #rel_all oa.map2 matches 1 if score #h27_5 oa.map2 matches 0 run forceload remove ~80 ~-96
execute if score #rel_all oa.map2 matches 1 if score #h27_6 oa.map2 matches 0 run forceload remove ~96 ~-122
execute if score #rel_all oa.map2 matches 1 if score #h27_7 oa.map2 matches 0 run forceload remove ~96 ~-112
execute if score #rel_all oa.map2 matches 1 if score #h27_8 oa.map2 matches 0 run forceload remove ~96 ~-96
execute if score #rel_all oa.map2 matches 1 if score #h27_9 oa.map2 matches 0 run forceload remove ~112 ~-122
execute if score #rel_all oa.map2 matches 1 if score #h27_10 oa.map2 matches 0 run forceload remove ~112 ~-112
execute if score #rel_all oa.map2 matches 1 if score #h27_11 oa.map2 matches 0 run forceload remove ~112 ~-96
data modify storage oa_map2:job holding set value 0b
