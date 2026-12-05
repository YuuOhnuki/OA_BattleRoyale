execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h34_0 oa.map2 run forceload query ~-42 ~-82
execute store success score #h34_1 oa.map2 run forceload query ~-42 ~-80
execute store success score #h34_2 oa.map2 run forceload query ~-42 ~-64
execute store success score #h34_3 oa.map2 run forceload query ~-42 ~-48
execute store success score #h34_4 oa.map2 run forceload query ~-32 ~-82
execute store success score #h34_5 oa.map2 run forceload query ~-32 ~-80
execute store success score #h34_6 oa.map2 run forceload query ~-32 ~-64
execute store success score #h34_7 oa.map2 run forceload query ~-32 ~-48
execute store success score #h34_8 oa.map2 run forceload query ~-16 ~-82
execute store success score #h34_9 oa.map2 run forceload query ~-16 ~-80
execute store success score #h34_10 oa.map2 run forceload query ~-16 ~-64
execute store success score #h34_11 oa.map2 run forceload query ~-16 ~-48
forceload add ~-42 ~-82 ~-3 ~-43
forceload add ~-82 ~-82 ~-43 ~-43
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
