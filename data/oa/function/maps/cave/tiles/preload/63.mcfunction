execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h64_0 oa.map2 run forceload query ~-42 ~38
execute store success score #h64_1 oa.map2 run forceload query ~-42 ~48
execute store success score #h64_2 oa.map2 run forceload query ~-42 ~64
execute store success score #h64_3 oa.map2 run forceload query ~-32 ~38
execute store success score #h64_4 oa.map2 run forceload query ~-32 ~48
execute store success score #h64_5 oa.map2 run forceload query ~-32 ~64
execute store success score #h64_6 oa.map2 run forceload query ~-16 ~38
execute store success score #h64_7 oa.map2 run forceload query ~-16 ~48
execute store success score #h64_8 oa.map2 run forceload query ~-16 ~64
forceload add ~-42 ~38 ~-3 ~77
forceload add ~-82 ~38 ~-43 ~77
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
