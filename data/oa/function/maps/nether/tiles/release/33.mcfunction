execute if score #had0 oa.map2 matches 0 run forceload remove ~-80 ~-80
execute if score #had1 oa.map2 matches 0 run forceload remove ~-80 ~-64
execute if score #had2 oa.map2 matches 0 run forceload remove ~-80 ~-48
execute if score #had3 oa.map2 matches 0 run forceload remove ~-64 ~-80
execute if score #had4 oa.map2 matches 0 run forceload remove ~-64 ~-64
execute if score #had5 oa.map2 matches 0 run forceload remove ~-64 ~-48
execute if score #had6 oa.map2 matches 0 run forceload remove ~-48 ~-80
execute if score #had7 oa.map2 matches 0 run forceload remove ~-48 ~-64
execute if score #had8 oa.map2 matches 0 run forceload remove ~-48 ~-48
data modify storage oa_map2:job holding set value 0b
