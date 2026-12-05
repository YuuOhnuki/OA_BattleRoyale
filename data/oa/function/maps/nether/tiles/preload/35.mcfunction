execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h36_0 oa.map2 run forceload query ~38 ~-82
execute store success score #h36_1 oa.map2 run forceload query ~38 ~-80
execute store success score #h36_2 oa.map2 run forceload query ~38 ~-64
execute store success score #h36_3 oa.map2 run forceload query ~38 ~-48
execute store success score #h36_4 oa.map2 run forceload query ~48 ~-82
execute store success score #h36_5 oa.map2 run forceload query ~48 ~-80
execute store success score #h36_6 oa.map2 run forceload query ~48 ~-64
execute store success score #h36_7 oa.map2 run forceload query ~48 ~-48
execute store success score #h36_8 oa.map2 run forceload query ~64 ~-82
execute store success score #h36_9 oa.map2 run forceload query ~64 ~-80
execute store success score #h36_10 oa.map2 run forceload query ~64 ~-64
execute store success score #h36_11 oa.map2 run forceload query ~64 ~-48
forceload add ~38 ~-82 ~77 ~-43
forceload add ~-2 ~-82 ~37 ~-43
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
