execute if score #had0 oa.map2 matches 0 run forceload remove ~-42 ~-2
execute if score #had1 oa.map2 matches 0 run forceload remove ~-42 ~0
execute if score #had2 oa.map2 matches 0 run forceload remove ~-42 ~16
execute if score #had3 oa.map2 matches 0 run forceload remove ~-42 ~32
execute if score #had4 oa.map2 matches 0 run forceload remove ~-32 ~-2
execute if score #had5 oa.map2 matches 0 run forceload remove ~-32 ~0
execute if score #had6 oa.map2 matches 0 run forceload remove ~-32 ~16
execute if score #had7 oa.map2 matches 0 run forceload remove ~-32 ~32
execute if score #had8 oa.map2 matches 0 run forceload remove ~-16 ~-2
execute if score #had9 oa.map2 matches 0 run forceload remove ~-16 ~0
execute if score #had10 oa.map2 matches 0 run forceload remove ~-16 ~16
execute if score #had11 oa.map2 matches 0 run forceload remove ~-16 ~32
data modify storage oa_map2:job holding set value 0b
