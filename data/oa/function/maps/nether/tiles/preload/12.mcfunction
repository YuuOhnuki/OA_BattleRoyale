execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h13_0 oa.map2 run forceload query ~-82 ~-162
execute store success score #h13_1 oa.map2 run forceload query ~-82 ~-160
execute store success score #h13_2 oa.map2 run forceload query ~-82 ~-144
execute store success score #h13_3 oa.map2 run forceload query ~-82 ~-128
execute store success score #h13_4 oa.map2 run forceload query ~-80 ~-162
execute store success score #h13_5 oa.map2 run forceload query ~-80 ~-160
execute store success score #h13_6 oa.map2 run forceload query ~-80 ~-144
execute store success score #h13_7 oa.map2 run forceload query ~-80 ~-128
execute store success score #h13_8 oa.map2 run forceload query ~-64 ~-162
execute store success score #h13_9 oa.map2 run forceload query ~-64 ~-160
execute store success score #h13_10 oa.map2 run forceload query ~-64 ~-144
execute store success score #h13_11 oa.map2 run forceload query ~-64 ~-128
execute store success score #h13_12 oa.map2 run forceload query ~-48 ~-162
execute store success score #h13_13 oa.map2 run forceload query ~-48 ~-160
execute store success score #h13_14 oa.map2 run forceload query ~-48 ~-144
execute store success score #h13_15 oa.map2 run forceload query ~-48 ~-128
forceload add ~-82 ~-162 ~-43 ~-123
forceload add ~-122 ~-162 ~-83 ~-123
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
