execute if score #h89_0 oa.map2 matches 0 run forceload remove ~158 ~118
execute if score #h89_1 oa.map2 matches 0 run forceload remove ~158 ~128
execute if score #h89_2 oa.map2 matches 0 run forceload remove ~158 ~144
execute if score #h89_3 oa.map2 matches 0 run forceload remove ~160 ~118
execute if score #h89_4 oa.map2 matches 0 run forceload remove ~160 ~128
execute if score #h89_5 oa.map2 matches 0 run forceload remove ~160 ~144
execute if score #h89_6 oa.map2 matches 0 run forceload remove ~176 ~118
execute if score #h89_7 oa.map2 matches 0 run forceload remove ~176 ~128
execute if score #h89_8 oa.map2 matches 0 run forceload remove ~176 ~144
execute if score #h89_9 oa.map2 matches 0 run forceload remove ~192 ~118
execute if score #h89_10 oa.map2 matches 0 run forceload remove ~192 ~128
execute if score #h89_11 oa.map2 matches 0 run forceload remove ~192 ~144
execute if score #rel_all oa.map2 matches 1 if score #h90_0 oa.map2 matches 0 run forceload remove ~-202 ~158
execute if score #rel_all oa.map2 matches 1 if score #h90_1 oa.map2 matches 0 run forceload remove ~-202 ~160
execute if score #rel_all oa.map2 matches 1 if score #h90_2 oa.map2 matches 0 run forceload remove ~-202 ~176
execute if score #rel_all oa.map2 matches 1 if score #h90_3 oa.map2 matches 0 run forceload remove ~-202 ~192
execute if score #rel_all oa.map2 matches 1 if score #h90_4 oa.map2 matches 0 run forceload remove ~-192 ~158
execute if score #rel_all oa.map2 matches 1 if score #h90_5 oa.map2 matches 0 run forceload remove ~-192 ~160
execute if score #rel_all oa.map2 matches 1 if score #h90_6 oa.map2 matches 0 run forceload remove ~-192 ~176
execute if score #rel_all oa.map2 matches 1 if score #h90_7 oa.map2 matches 0 run forceload remove ~-192 ~192
execute if score #rel_all oa.map2 matches 1 if score #h90_8 oa.map2 matches 0 run forceload remove ~-176 ~158
execute if score #rel_all oa.map2 matches 1 if score #h90_9 oa.map2 matches 0 run forceload remove ~-176 ~160
execute if score #rel_all oa.map2 matches 1 if score #h90_10 oa.map2 matches 0 run forceload remove ~-176 ~176
execute if score #rel_all oa.map2 matches 1 if score #h90_11 oa.map2 matches 0 run forceload remove ~-176 ~192
data modify storage oa_map2:job holding set value 0b
