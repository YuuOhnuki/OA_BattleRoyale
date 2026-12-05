execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h63_0 oa.map2 run forceload query ~-82 ~38
execute store success score #h63_1 oa.map2 run forceload query ~-82 ~48
execute store success score #h63_2 oa.map2 run forceload query ~-82 ~64
execute store success score #h63_3 oa.map2 run forceload query ~-80 ~38
execute store success score #h63_4 oa.map2 run forceload query ~-80 ~48
execute store success score #h63_5 oa.map2 run forceload query ~-80 ~64
execute store success score #h63_6 oa.map2 run forceload query ~-64 ~38
execute store success score #h63_7 oa.map2 run forceload query ~-64 ~48
execute store success score #h63_8 oa.map2 run forceload query ~-64 ~64
execute store success score #h63_9 oa.map2 run forceload query ~-48 ~38
execute store success score #h63_10 oa.map2 run forceload query ~-48 ~48
execute store success score #h63_11 oa.map2 run forceload query ~-48 ~64
forceload add ~-82 ~38 ~-43 ~77
forceload add ~-122 ~38 ~-83 ~77
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
