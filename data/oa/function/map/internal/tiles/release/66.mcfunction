execute if score #h66_0 oa.map2 matches 0 run forceload remove ~38 ~38
execute if score #h66_1 oa.map2 matches 0 run forceload remove ~38 ~48
execute if score #h66_2 oa.map2 matches 0 run forceload remove ~38 ~64
execute if score #h66_3 oa.map2 matches 0 run forceload remove ~48 ~38
execute if score #h66_4 oa.map2 matches 0 run forceload remove ~48 ~48
execute if score #h66_5 oa.map2 matches 0 run forceload remove ~48 ~64
execute if score #h66_6 oa.map2 matches 0 run forceload remove ~64 ~38
execute if score #h66_7 oa.map2 matches 0 run forceload remove ~64 ~48
execute if score #h66_8 oa.map2 matches 0 run forceload remove ~64 ~64
execute if score #rel_all oa.map2 matches 1 if score #h67_0 oa.map2 matches 0 run forceload remove ~78 ~38
execute if score #rel_all oa.map2 matches 1 if score #h67_1 oa.map2 matches 0 run forceload remove ~78 ~48
execute if score #rel_all oa.map2 matches 1 if score #h67_2 oa.map2 matches 0 run forceload remove ~78 ~64
execute if score #rel_all oa.map2 matches 1 if score #h67_3 oa.map2 matches 0 run forceload remove ~80 ~38
execute if score #rel_all oa.map2 matches 1 if score #h67_4 oa.map2 matches 0 run forceload remove ~80 ~48
execute if score #rel_all oa.map2 matches 1 if score #h67_5 oa.map2 matches 0 run forceload remove ~80 ~64
execute if score #rel_all oa.map2 matches 1 if score #h67_6 oa.map2 matches 0 run forceload remove ~96 ~38
execute if score #rel_all oa.map2 matches 1 if score #h67_7 oa.map2 matches 0 run forceload remove ~96 ~48
execute if score #rel_all oa.map2 matches 1 if score #h67_8 oa.map2 matches 0 run forceload remove ~96 ~64
execute if score #rel_all oa.map2 matches 1 if score #h67_9 oa.map2 matches 0 run forceload remove ~112 ~38
execute if score #rel_all oa.map2 matches 1 if score #h67_10 oa.map2 matches 0 run forceload remove ~112 ~48
execute if score #rel_all oa.map2 matches 1 if score #h67_11 oa.map2 matches 0 run forceload remove ~112 ~64
data modify storage oa_map2:job holding set value 0b
