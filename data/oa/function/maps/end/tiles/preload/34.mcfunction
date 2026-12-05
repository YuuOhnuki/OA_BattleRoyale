execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h35_0 oa.map2 run forceload query ~-2 ~-82
execute store success score #h35_1 oa.map2 run forceload query ~-2 ~-80
execute store success score #h35_2 oa.map2 run forceload query ~-2 ~-64
execute store success score #h35_3 oa.map2 run forceload query ~-2 ~-48
execute store success score #h35_4 oa.map2 run forceload query ~0 ~-82
execute store success score #h35_5 oa.map2 run forceload query ~0 ~-80
execute store success score #h35_6 oa.map2 run forceload query ~0 ~-64
execute store success score #h35_7 oa.map2 run forceload query ~0 ~-48
execute store success score #h35_8 oa.map2 run forceload query ~16 ~-82
execute store success score #h35_9 oa.map2 run forceload query ~16 ~-80
execute store success score #h35_10 oa.map2 run forceload query ~16 ~-64
execute store success score #h35_11 oa.map2 run forceload query ~16 ~-48
execute store success score #h35_12 oa.map2 run forceload query ~32 ~-82
execute store success score #h35_13 oa.map2 run forceload query ~32 ~-80
execute store success score #h35_14 oa.map2 run forceload query ~32 ~-64
execute store success score #h35_15 oa.map2 run forceload query ~32 ~-48
forceload add ~-2 ~-82 ~37 ~-43
forceload add ~-42 ~-82 ~-3 ~-43
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
