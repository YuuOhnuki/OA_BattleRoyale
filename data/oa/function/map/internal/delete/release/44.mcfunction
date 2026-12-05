execute if score #had0 oa.map2 matches 0 run forceload remove ~-42 ~-42
execute if score #had1 oa.map2 matches 0 run forceload remove ~-42 ~-32
execute if score #had2 oa.map2 matches 0 run forceload remove ~-42 ~-16
execute if score #had3 oa.map2 matches 0 run forceload remove ~-32 ~-42
execute if score #had4 oa.map2 matches 0 run forceload remove ~-32 ~-32
execute if score #had5 oa.map2 matches 0 run forceload remove ~-32 ~-16
execute if score #had6 oa.map2 matches 0 run forceload remove ~-16 ~-42
execute if score #had7 oa.map2 matches 0 run forceload remove ~-16 ~-32
execute if score #had8 oa.map2 matches 0 run forceload remove ~-16 ~-16
data modify storage oa_map2:job holding set value 0b
