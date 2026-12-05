execute if score #h55_0 oa.map2 matches 0 run forceload remove ~-2 ~-2
execute if score #h55_1 oa.map2 matches 0 run forceload remove ~-2 ~0
execute if score #h55_2 oa.map2 matches 0 run forceload remove ~-2 ~16
execute if score #h55_3 oa.map2 matches 0 run forceload remove ~-2 ~32
execute if score #h55_4 oa.map2 matches 0 run forceload remove ~0 ~-2
execute if score #h55_5 oa.map2 matches 0 run forceload remove ~0 ~0
execute if score #h55_6 oa.map2 matches 0 run forceload remove ~0 ~16
execute if score #h55_7 oa.map2 matches 0 run forceload remove ~0 ~32
execute if score #h55_8 oa.map2 matches 0 run forceload remove ~16 ~-2
execute if score #h55_9 oa.map2 matches 0 run forceload remove ~16 ~0
execute if score #h55_10 oa.map2 matches 0 run forceload remove ~16 ~16
execute if score #h55_11 oa.map2 matches 0 run forceload remove ~16 ~32
execute if score #h55_12 oa.map2 matches 0 run forceload remove ~32 ~-2
execute if score #h55_13 oa.map2 matches 0 run forceload remove ~32 ~0
execute if score #h55_14 oa.map2 matches 0 run forceload remove ~32 ~16
execute if score #h55_15 oa.map2 matches 0 run forceload remove ~32 ~32
execute if score #rel_all oa.map2 matches 1 if score #h56_0 oa.map2 matches 0 run forceload remove ~38 ~-2
execute if score #rel_all oa.map2 matches 1 if score #h56_1 oa.map2 matches 0 run forceload remove ~38 ~0
execute if score #rel_all oa.map2 matches 1 if score #h56_2 oa.map2 matches 0 run forceload remove ~38 ~16
execute if score #rel_all oa.map2 matches 1 if score #h56_3 oa.map2 matches 0 run forceload remove ~38 ~32
execute if score #rel_all oa.map2 matches 1 if score #h56_4 oa.map2 matches 0 run forceload remove ~48 ~-2
execute if score #rel_all oa.map2 matches 1 if score #h56_5 oa.map2 matches 0 run forceload remove ~48 ~0
execute if score #rel_all oa.map2 matches 1 if score #h56_6 oa.map2 matches 0 run forceload remove ~48 ~16
execute if score #rel_all oa.map2 matches 1 if score #h56_7 oa.map2 matches 0 run forceload remove ~48 ~32
execute if score #rel_all oa.map2 matches 1 if score #h56_8 oa.map2 matches 0 run forceload remove ~64 ~-2
execute if score #rel_all oa.map2 matches 1 if score #h56_9 oa.map2 matches 0 run forceload remove ~64 ~0
execute if score #rel_all oa.map2 matches 1 if score #h56_10 oa.map2 matches 0 run forceload remove ~64 ~16
execute if score #rel_all oa.map2 matches 1 if score #h56_11 oa.map2 matches 0 run forceload remove ~64 ~32
data modify storage oa_map2:job holding set value 0b
