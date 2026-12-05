execute if score #h43_0 oa.map2 matches 0 run forceload remove ~-82 ~-42
execute if score #h43_1 oa.map2 matches 0 run forceload remove ~-82 ~-32
execute if score #h43_2 oa.map2 matches 0 run forceload remove ~-82 ~-16
execute if score #h43_3 oa.map2 matches 0 run forceload remove ~-80 ~-42
execute if score #h43_4 oa.map2 matches 0 run forceload remove ~-80 ~-32
execute if score #h43_5 oa.map2 matches 0 run forceload remove ~-80 ~-16
execute if score #h43_6 oa.map2 matches 0 run forceload remove ~-64 ~-42
execute if score #h43_7 oa.map2 matches 0 run forceload remove ~-64 ~-32
execute if score #h43_8 oa.map2 matches 0 run forceload remove ~-64 ~-16
execute if score #h43_9 oa.map2 matches 0 run forceload remove ~-48 ~-42
execute if score #h43_10 oa.map2 matches 0 run forceload remove ~-48 ~-32
execute if score #h43_11 oa.map2 matches 0 run forceload remove ~-48 ~-16
execute if score #rel_all oa.map2 matches 1 if score #h44_0 oa.map2 matches 0 run forceload remove ~-42 ~-42
execute if score #rel_all oa.map2 matches 1 if score #h44_1 oa.map2 matches 0 run forceload remove ~-42 ~-32
execute if score #rel_all oa.map2 matches 1 if score #h44_2 oa.map2 matches 0 run forceload remove ~-42 ~-16
execute if score #rel_all oa.map2 matches 1 if score #h44_3 oa.map2 matches 0 run forceload remove ~-32 ~-42
execute if score #rel_all oa.map2 matches 1 if score #h44_4 oa.map2 matches 0 run forceload remove ~-32 ~-32
execute if score #rel_all oa.map2 matches 1 if score #h44_5 oa.map2 matches 0 run forceload remove ~-32 ~-16
execute if score #rel_all oa.map2 matches 1 if score #h44_6 oa.map2 matches 0 run forceload remove ~-16 ~-42
execute if score #rel_all oa.map2 matches 1 if score #h44_7 oa.map2 matches 0 run forceload remove ~-16 ~-32
execute if score #rel_all oa.map2 matches 1 if score #h44_8 oa.map2 matches 0 run forceload remove ~-16 ~-16
data modify storage oa_map2:job holding set value 0b
