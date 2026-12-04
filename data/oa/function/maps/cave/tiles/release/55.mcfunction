execute if score #had0 oa.map2 matches 0 run forceload remove ~-2 ~-2
execute if score #had1 oa.map2 matches 0 run forceload remove ~-2 ~0
execute if score #had2 oa.map2 matches 0 run forceload remove ~-2 ~16
execute if score #had3 oa.map2 matches 0 run forceload remove ~-2 ~32
execute if score #had4 oa.map2 matches 0 run forceload remove ~0 ~-2
execute if score #had5 oa.map2 matches 0 run forceload remove ~0 ~0
execute if score #had6 oa.map2 matches 0 run forceload remove ~0 ~16
execute if score #had7 oa.map2 matches 0 run forceload remove ~0 ~32
execute if score #had8 oa.map2 matches 0 run forceload remove ~16 ~-2
execute if score #had9 oa.map2 matches 0 run forceload remove ~16 ~0
execute if score #had10 oa.map2 matches 0 run forceload remove ~16 ~16
execute if score #had11 oa.map2 matches 0 run forceload remove ~16 ~32
execute if score #had12 oa.map2 matches 0 run forceload remove ~32 ~-2
execute if score #had13 oa.map2 matches 0 run forceload remove ~32 ~0
execute if score #had14 oa.map2 matches 0 run forceload remove ~32 ~16
execute if score #had15 oa.map2 matches 0 run forceload remove ~32 ~32
data modify storage oa_map2:job holding set value 0b
