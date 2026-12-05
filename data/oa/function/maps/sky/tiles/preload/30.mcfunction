execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h31_0 oa.map2 run forceload query ~-162 ~-82
execute store success score #h31_1 oa.map2 run forceload query ~-162 ~-80
execute store success score #h31_2 oa.map2 run forceload query ~-162 ~-64
execute store success score #h31_3 oa.map2 run forceload query ~-162 ~-48
execute store success score #h31_4 oa.map2 run forceload query ~-160 ~-82
execute store success score #h31_5 oa.map2 run forceload query ~-160 ~-80
execute store success score #h31_6 oa.map2 run forceload query ~-160 ~-64
execute store success score #h31_7 oa.map2 run forceload query ~-160 ~-48
execute store success score #h31_8 oa.map2 run forceload query ~-144 ~-82
execute store success score #h31_9 oa.map2 run forceload query ~-144 ~-80
execute store success score #h31_10 oa.map2 run forceload query ~-144 ~-64
execute store success score #h31_11 oa.map2 run forceload query ~-144 ~-48
execute store success score #h31_12 oa.map2 run forceload query ~-128 ~-82
execute store success score #h31_13 oa.map2 run forceload query ~-128 ~-80
execute store success score #h31_14 oa.map2 run forceload query ~-128 ~-64
execute store success score #h31_15 oa.map2 run forceload query ~-128 ~-48
forceload add ~-162 ~-82 ~-123 ~-43
forceload add ~-202 ~-82 ~-163 ~-43
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
