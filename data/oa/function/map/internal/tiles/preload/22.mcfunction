execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h23_0 oa.map2 run forceload query ~-82 ~-122
execute store success score #h23_1 oa.map2 run forceload query ~-82 ~-112
execute store success score #h23_2 oa.map2 run forceload query ~-82 ~-96
execute store success score #h23_3 oa.map2 run forceload query ~-80 ~-122
execute store success score #h23_4 oa.map2 run forceload query ~-80 ~-112
execute store success score #h23_5 oa.map2 run forceload query ~-80 ~-96
execute store success score #h23_6 oa.map2 run forceload query ~-64 ~-122
execute store success score #h23_7 oa.map2 run forceload query ~-64 ~-112
execute store success score #h23_8 oa.map2 run forceload query ~-64 ~-96
execute store success score #h23_9 oa.map2 run forceload query ~-48 ~-122
execute store success score #h23_10 oa.map2 run forceload query ~-48 ~-112
execute store success score #h23_11 oa.map2 run forceload query ~-48 ~-96
forceload add ~-82 ~-122 ~-43 ~-83
forceload add ~-122 ~-122 ~-83 ~-83
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
