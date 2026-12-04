execute if score #had0 oa.map2 matches 0 run forceload remove ~0 ~-40
execute if score #had1 oa.map2 matches 0 run forceload remove ~0 ~-32
execute if score #had2 oa.map2 matches 0 run forceload remove ~0 ~-16
execute if score #had3 oa.map2 matches 0 run forceload remove ~16 ~-40
execute if score #had4 oa.map2 matches 0 run forceload remove ~16 ~-32
execute if score #had5 oa.map2 matches 0 run forceload remove ~16 ~-16
execute if score #had6 oa.map2 matches 0 run forceload remove ~32 ~-40
execute if score #had7 oa.map2 matches 0 run forceload remove ~32 ~-32
execute if score #had8 oa.map2 matches 0 run forceload remove ~32 ~-16
data modify storage oa_map2:job holding set value 0b
