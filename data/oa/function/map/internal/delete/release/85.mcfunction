execute if score #had0 oa.map2 matches 0 run forceload remove ~-2 ~118
execute if score #had1 oa.map2 matches 0 run forceload remove ~-2 ~128
execute if score #had2 oa.map2 matches 0 run forceload remove ~-2 ~144
execute if score #had3 oa.map2 matches 0 run forceload remove ~0 ~118
execute if score #had4 oa.map2 matches 0 run forceload remove ~0 ~128
execute if score #had5 oa.map2 matches 0 run forceload remove ~0 ~144
execute if score #had6 oa.map2 matches 0 run forceload remove ~16 ~118
execute if score #had7 oa.map2 matches 0 run forceload remove ~16 ~128
execute if score #had8 oa.map2 matches 0 run forceload remove ~16 ~144
execute if score #had9 oa.map2 matches 0 run forceload remove ~32 ~118
execute if score #had10 oa.map2 matches 0 run forceload remove ~32 ~128
execute if score #had11 oa.map2 matches 0 run forceload remove ~32 ~144
data modify storage oa_map2:job holding set value 0b
