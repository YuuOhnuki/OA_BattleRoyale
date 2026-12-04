execute if score #had0 oa.map2 matches 0 run forceload remove ~160 ~-200
execute if score #had1 oa.map2 matches 0 run forceload remove ~160 ~-192
execute if score #had2 oa.map2 matches 0 run forceload remove ~160 ~-176
execute if score #had3 oa.map2 matches 0 run forceload remove ~176 ~-200
execute if score #had4 oa.map2 matches 0 run forceload remove ~176 ~-192
execute if score #had5 oa.map2 matches 0 run forceload remove ~176 ~-176
execute if score #had6 oa.map2 matches 0 run forceload remove ~192 ~-200
execute if score #had7 oa.map2 matches 0 run forceload remove ~192 ~-192
execute if score #had8 oa.map2 matches 0 run forceload remove ~192 ~-176
data modify storage oa_map2:job holding set value 0b
