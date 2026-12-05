execute if score #h81_0 oa.map2 matches 0 run forceload remove ~-162 ~118
execute if score #h81_1 oa.map2 matches 0 run forceload remove ~-162 ~128
execute if score #h81_2 oa.map2 matches 0 run forceload remove ~-162 ~144
execute if score #h81_3 oa.map2 matches 0 run forceload remove ~-160 ~118
execute if score #h81_4 oa.map2 matches 0 run forceload remove ~-160 ~128
execute if score #h81_5 oa.map2 matches 0 run forceload remove ~-160 ~144
execute if score #h81_6 oa.map2 matches 0 run forceload remove ~-144 ~118
execute if score #h81_7 oa.map2 matches 0 run forceload remove ~-144 ~128
execute if score #h81_8 oa.map2 matches 0 run forceload remove ~-144 ~144
execute if score #h81_9 oa.map2 matches 0 run forceload remove ~-128 ~118
execute if score #h81_10 oa.map2 matches 0 run forceload remove ~-128 ~128
execute if score #h81_11 oa.map2 matches 0 run forceload remove ~-128 ~144
execute if score #rel_all oa.map2 matches 1 if score #h82_0 oa.map2 matches 0 run forceload remove ~-122 ~118
execute if score #rel_all oa.map2 matches 1 if score #h82_1 oa.map2 matches 0 run forceload remove ~-122 ~128
execute if score #rel_all oa.map2 matches 1 if score #h82_2 oa.map2 matches 0 run forceload remove ~-122 ~144
execute if score #rel_all oa.map2 matches 1 if score #h82_3 oa.map2 matches 0 run forceload remove ~-112 ~118
execute if score #rel_all oa.map2 matches 1 if score #h82_4 oa.map2 matches 0 run forceload remove ~-112 ~128
execute if score #rel_all oa.map2 matches 1 if score #h82_5 oa.map2 matches 0 run forceload remove ~-112 ~144
execute if score #rel_all oa.map2 matches 1 if score #h82_6 oa.map2 matches 0 run forceload remove ~-96 ~118
execute if score #rel_all oa.map2 matches 1 if score #h82_7 oa.map2 matches 0 run forceload remove ~-96 ~128
execute if score #rel_all oa.map2 matches 1 if score #h82_8 oa.map2 matches 0 run forceload remove ~-96 ~144
data modify storage oa_map2:job holding set value 0b
