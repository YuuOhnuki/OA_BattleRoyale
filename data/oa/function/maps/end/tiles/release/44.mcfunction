execute if score #h44_0 oa.map2 matches 0 run forceload remove ~-42 ~-42
execute if score #h44_1 oa.map2 matches 0 run forceload remove ~-42 ~-32
execute if score #h44_2 oa.map2 matches 0 run forceload remove ~-42 ~-16
execute if score #h44_3 oa.map2 matches 0 run forceload remove ~-32 ~-42
execute if score #h44_4 oa.map2 matches 0 run forceload remove ~-32 ~-32
execute if score #h44_5 oa.map2 matches 0 run forceload remove ~-32 ~-16
execute if score #h44_6 oa.map2 matches 0 run forceload remove ~-16 ~-42
execute if score #h44_7 oa.map2 matches 0 run forceload remove ~-16 ~-32
execute if score #h44_8 oa.map2 matches 0 run forceload remove ~-16 ~-16
execute if score #rel_all oa.map2 matches 1 if score #h45_0 oa.map2 matches 0 run forceload remove ~-2 ~-42
execute if score #rel_all oa.map2 matches 1 if score #h45_1 oa.map2 matches 0 run forceload remove ~-2 ~-32
execute if score #rel_all oa.map2 matches 1 if score #h45_2 oa.map2 matches 0 run forceload remove ~-2 ~-16
execute if score #rel_all oa.map2 matches 1 if score #h45_3 oa.map2 matches 0 run forceload remove ~0 ~-42
execute if score #rel_all oa.map2 matches 1 if score #h45_4 oa.map2 matches 0 run forceload remove ~0 ~-32
execute if score #rel_all oa.map2 matches 1 if score #h45_5 oa.map2 matches 0 run forceload remove ~0 ~-16
execute if score #rel_all oa.map2 matches 1 if score #h45_6 oa.map2 matches 0 run forceload remove ~16 ~-42
execute if score #rel_all oa.map2 matches 1 if score #h45_7 oa.map2 matches 0 run forceload remove ~16 ~-32
execute if score #rel_all oa.map2 matches 1 if score #h45_8 oa.map2 matches 0 run forceload remove ~16 ~-16
execute if score #rel_all oa.map2 matches 1 if score #h45_9 oa.map2 matches 0 run forceload remove ~32 ~-42
execute if score #rel_all oa.map2 matches 1 if score #h45_10 oa.map2 matches 0 run forceload remove ~32 ~-32
execute if score #rel_all oa.map2 matches 1 if score #h45_11 oa.map2 matches 0 run forceload remove ~32 ~-16
data modify storage oa_map2:job holding set value 0b
