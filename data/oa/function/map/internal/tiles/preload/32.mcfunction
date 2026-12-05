execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h33_0 oa.map2 run forceload query ~-82 ~-82
execute store success score #h33_1 oa.map2 run forceload query ~-82 ~-80
execute store success score #h33_2 oa.map2 run forceload query ~-82 ~-64
execute store success score #h33_3 oa.map2 run forceload query ~-82 ~-48
execute store success score #h33_4 oa.map2 run forceload query ~-80 ~-82
execute store success score #h33_5 oa.map2 run forceload query ~-80 ~-80
execute store success score #h33_6 oa.map2 run forceload query ~-80 ~-64
execute store success score #h33_7 oa.map2 run forceload query ~-80 ~-48
execute store success score #h33_8 oa.map2 run forceload query ~-64 ~-82
execute store success score #h33_9 oa.map2 run forceload query ~-64 ~-80
execute store success score #h33_10 oa.map2 run forceload query ~-64 ~-64
execute store success score #h33_11 oa.map2 run forceload query ~-64 ~-48
execute store success score #h33_12 oa.map2 run forceload query ~-48 ~-82
execute store success score #h33_13 oa.map2 run forceload query ~-48 ~-80
execute store success score #h33_14 oa.map2 run forceload query ~-48 ~-64
execute store success score #h33_15 oa.map2 run forceload query ~-48 ~-48
forceload add ~-82 ~-82 ~-43 ~-43
forceload add ~-122 ~-82 ~-83 ~-43
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
