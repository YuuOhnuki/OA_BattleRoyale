execute if score #had0 oa.map2 matches 0 run forceload remove ~-42 ~38
execute if score #had1 oa.map2 matches 0 run forceload remove ~-42 ~48
execute if score #had2 oa.map2 matches 0 run forceload remove ~-42 ~64
execute if score #had3 oa.map2 matches 0 run forceload remove ~-32 ~38
execute if score #had4 oa.map2 matches 0 run forceload remove ~-32 ~48
execute if score #had5 oa.map2 matches 0 run forceload remove ~-32 ~64
execute if score #had6 oa.map2 matches 0 run forceload remove ~-16 ~38
execute if score #had7 oa.map2 matches 0 run forceload remove ~-16 ~48
execute if score #had8 oa.map2 matches 0 run forceload remove ~-16 ~64
data modify storage oa_map2:job holding set value 0b
