execute if score #h86_0 oa.map2 matches 0 run forceload remove ~38 ~118
execute if score #h86_1 oa.map2 matches 0 run forceload remove ~38 ~128
execute if score #h86_2 oa.map2 matches 0 run forceload remove ~38 ~144
execute if score #h86_3 oa.map2 matches 0 run forceload remove ~48 ~118
execute if score #h86_4 oa.map2 matches 0 run forceload remove ~48 ~128
execute if score #h86_5 oa.map2 matches 0 run forceload remove ~48 ~144
execute if score #h86_6 oa.map2 matches 0 run forceload remove ~64 ~118
execute if score #h86_7 oa.map2 matches 0 run forceload remove ~64 ~128
execute if score #h86_8 oa.map2 matches 0 run forceload remove ~64 ~144
execute if score #rel_all oa.map2 matches 1 if score #h87_0 oa.map2 matches 0 run forceload remove ~78 ~118
execute if score #rel_all oa.map2 matches 1 if score #h87_1 oa.map2 matches 0 run forceload remove ~78 ~128
execute if score #rel_all oa.map2 matches 1 if score #h87_2 oa.map2 matches 0 run forceload remove ~78 ~144
execute if score #rel_all oa.map2 matches 1 if score #h87_3 oa.map2 matches 0 run forceload remove ~80 ~118
execute if score #rel_all oa.map2 matches 1 if score #h87_4 oa.map2 matches 0 run forceload remove ~80 ~128
execute if score #rel_all oa.map2 matches 1 if score #h87_5 oa.map2 matches 0 run forceload remove ~80 ~144
execute if score #rel_all oa.map2 matches 1 if score #h87_6 oa.map2 matches 0 run forceload remove ~96 ~118
execute if score #rel_all oa.map2 matches 1 if score #h87_7 oa.map2 matches 0 run forceload remove ~96 ~128
execute if score #rel_all oa.map2 matches 1 if score #h87_8 oa.map2 matches 0 run forceload remove ~96 ~144
execute if score #rel_all oa.map2 matches 1 if score #h87_9 oa.map2 matches 0 run forceload remove ~112 ~118
execute if score #rel_all oa.map2 matches 1 if score #h87_10 oa.map2 matches 0 run forceload remove ~112 ~128
execute if score #rel_all oa.map2 matches 1 if score #h87_11 oa.map2 matches 0 run forceload remove ~112 ~144
data modify storage oa_map2:job holding set value 0b
