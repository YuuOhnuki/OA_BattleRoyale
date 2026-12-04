execute if score #had0 oa.map2 matches 0 run forceload remove ~-120 ~-120
execute if score #had1 oa.map2 matches 0 run forceload remove ~-120 ~-112
execute if score #had2 oa.map2 matches 0 run forceload remove ~-120 ~-96
execute if score #had3 oa.map2 matches 0 run forceload remove ~-112 ~-120
execute if score #had4 oa.map2 matches 0 run forceload remove ~-112 ~-112
execute if score #had5 oa.map2 matches 0 run forceload remove ~-112 ~-96
execute if score #had6 oa.map2 matches 0 run forceload remove ~-96 ~-120
execute if score #had7 oa.map2 matches 0 run forceload remove ~-96 ~-112
execute if score #had8 oa.map2 matches 0 run forceload remove ~-96 ~-96
data modify storage oa_map2:job holding set value 0b
