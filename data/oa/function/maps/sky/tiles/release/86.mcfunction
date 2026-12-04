execute if score #had0 oa.map2 matches 0 run forceload remove ~38 ~118
execute if score #had1 oa.map2 matches 0 run forceload remove ~38 ~128
execute if score #had2 oa.map2 matches 0 run forceload remove ~38 ~144
execute if score #had3 oa.map2 matches 0 run forceload remove ~48 ~118
execute if score #had4 oa.map2 matches 0 run forceload remove ~48 ~128
execute if score #had5 oa.map2 matches 0 run forceload remove ~48 ~144
execute if score #had6 oa.map2 matches 0 run forceload remove ~64 ~118
execute if score #had7 oa.map2 matches 0 run forceload remove ~64 ~128
execute if score #had8 oa.map2 matches 0 run forceload remove ~64 ~144
data modify storage oa_map2:job holding set value 0b
