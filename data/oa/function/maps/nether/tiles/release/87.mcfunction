execute if score #h87_0 oa.map2 matches 0 run forceload remove ~78 ~118
execute if score #h87_1 oa.map2 matches 0 run forceload remove ~78 ~128
execute if score #h87_2 oa.map2 matches 0 run forceload remove ~78 ~144
execute if score #h87_3 oa.map2 matches 0 run forceload remove ~80 ~118
execute if score #h87_4 oa.map2 matches 0 run forceload remove ~80 ~128
execute if score #h87_5 oa.map2 matches 0 run forceload remove ~80 ~144
execute if score #h87_6 oa.map2 matches 0 run forceload remove ~96 ~118
execute if score #h87_7 oa.map2 matches 0 run forceload remove ~96 ~128
execute if score #h87_8 oa.map2 matches 0 run forceload remove ~96 ~144
execute if score #h87_9 oa.map2 matches 0 run forceload remove ~112 ~118
execute if score #h87_10 oa.map2 matches 0 run forceload remove ~112 ~128
execute if score #h87_11 oa.map2 matches 0 run forceload remove ~112 ~144
execute if score #rel_all oa.map2 matches 1 if score #h88_0 oa.map2 matches 0 run forceload remove ~118 ~118
execute if score #rel_all oa.map2 matches 1 if score #h88_1 oa.map2 matches 0 run forceload remove ~118 ~128
execute if score #rel_all oa.map2 matches 1 if score #h88_2 oa.map2 matches 0 run forceload remove ~118 ~144
execute if score #rel_all oa.map2 matches 1 if score #h88_3 oa.map2 matches 0 run forceload remove ~128 ~118
execute if score #rel_all oa.map2 matches 1 if score #h88_4 oa.map2 matches 0 run forceload remove ~128 ~128
execute if score #rel_all oa.map2 matches 1 if score #h88_5 oa.map2 matches 0 run forceload remove ~128 ~144
execute if score #rel_all oa.map2 matches 1 if score #h88_6 oa.map2 matches 0 run forceload remove ~144 ~118
execute if score #rel_all oa.map2 matches 1 if score #h88_7 oa.map2 matches 0 run forceload remove ~144 ~128
execute if score #rel_all oa.map2 matches 1 if score #h88_8 oa.map2 matches 0 run forceload remove ~144 ~144
data modify storage oa_map2:job holding set value 0b
