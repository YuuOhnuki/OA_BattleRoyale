execute if score #h88_0 oa.map2 matches 0 run forceload remove ~118 ~118
execute if score #h88_1 oa.map2 matches 0 run forceload remove ~118 ~128
execute if score #h88_2 oa.map2 matches 0 run forceload remove ~118 ~144
execute if score #h88_3 oa.map2 matches 0 run forceload remove ~128 ~118
execute if score #h88_4 oa.map2 matches 0 run forceload remove ~128 ~128
execute if score #h88_5 oa.map2 matches 0 run forceload remove ~128 ~144
execute if score #h88_6 oa.map2 matches 0 run forceload remove ~144 ~118
execute if score #h88_7 oa.map2 matches 0 run forceload remove ~144 ~128
execute if score #h88_8 oa.map2 matches 0 run forceload remove ~144 ~144
execute if score #rel_all oa.map2 matches 1 if score #h89_0 oa.map2 matches 0 run forceload remove ~158 ~118
execute if score #rel_all oa.map2 matches 1 if score #h89_1 oa.map2 matches 0 run forceload remove ~158 ~128
execute if score #rel_all oa.map2 matches 1 if score #h89_2 oa.map2 matches 0 run forceload remove ~158 ~144
execute if score #rel_all oa.map2 matches 1 if score #h89_3 oa.map2 matches 0 run forceload remove ~160 ~118
execute if score #rel_all oa.map2 matches 1 if score #h89_4 oa.map2 matches 0 run forceload remove ~160 ~128
execute if score #rel_all oa.map2 matches 1 if score #h89_5 oa.map2 matches 0 run forceload remove ~160 ~144
execute if score #rel_all oa.map2 matches 1 if score #h89_6 oa.map2 matches 0 run forceload remove ~176 ~118
execute if score #rel_all oa.map2 matches 1 if score #h89_7 oa.map2 matches 0 run forceload remove ~176 ~128
execute if score #rel_all oa.map2 matches 1 if score #h89_8 oa.map2 matches 0 run forceload remove ~176 ~144
execute if score #rel_all oa.map2 matches 1 if score #h89_9 oa.map2 matches 0 run forceload remove ~192 ~118
execute if score #rel_all oa.map2 matches 1 if score #h89_10 oa.map2 matches 0 run forceload remove ~192 ~128
execute if score #rel_all oa.map2 matches 1 if score #h89_11 oa.map2 matches 0 run forceload remove ~192 ~144
data modify storage oa_map2:job holding set value 0b
