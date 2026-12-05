execute if score #h85_0 oa.map2 matches 0 run forceload remove ~-2 ~118
execute if score #h85_1 oa.map2 matches 0 run forceload remove ~-2 ~128
execute if score #h85_2 oa.map2 matches 0 run forceload remove ~-2 ~144
execute if score #h85_3 oa.map2 matches 0 run forceload remove ~0 ~118
execute if score #h85_4 oa.map2 matches 0 run forceload remove ~0 ~128
execute if score #h85_5 oa.map2 matches 0 run forceload remove ~0 ~144
execute if score #h85_6 oa.map2 matches 0 run forceload remove ~16 ~118
execute if score #h85_7 oa.map2 matches 0 run forceload remove ~16 ~128
execute if score #h85_8 oa.map2 matches 0 run forceload remove ~16 ~144
execute if score #h85_9 oa.map2 matches 0 run forceload remove ~32 ~118
execute if score #h85_10 oa.map2 matches 0 run forceload remove ~32 ~128
execute if score #h85_11 oa.map2 matches 0 run forceload remove ~32 ~144
execute if score #rel_all oa.map2 matches 1 if score #h86_0 oa.map2 matches 0 run forceload remove ~38 ~118
execute if score #rel_all oa.map2 matches 1 if score #h86_1 oa.map2 matches 0 run forceload remove ~38 ~128
execute if score #rel_all oa.map2 matches 1 if score #h86_2 oa.map2 matches 0 run forceload remove ~38 ~144
execute if score #rel_all oa.map2 matches 1 if score #h86_3 oa.map2 matches 0 run forceload remove ~48 ~118
execute if score #rel_all oa.map2 matches 1 if score #h86_4 oa.map2 matches 0 run forceload remove ~48 ~128
execute if score #rel_all oa.map2 matches 1 if score #h86_5 oa.map2 matches 0 run forceload remove ~48 ~144
execute if score #rel_all oa.map2 matches 1 if score #h86_6 oa.map2 matches 0 run forceload remove ~64 ~118
execute if score #rel_all oa.map2 matches 1 if score #h86_7 oa.map2 matches 0 run forceload remove ~64 ~128
execute if score #rel_all oa.map2 matches 1 if score #h86_8 oa.map2 matches 0 run forceload remove ~64 ~144
data modify storage oa_map2:job holding set value 0b
