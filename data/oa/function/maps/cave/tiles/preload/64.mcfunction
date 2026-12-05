execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h65_0 oa.map2 run forceload query ~-2 ~38
execute store success score #h65_1 oa.map2 run forceload query ~-2 ~48
execute store success score #h65_2 oa.map2 run forceload query ~-2 ~64
execute store success score #h65_3 oa.map2 run forceload query ~0 ~38
execute store success score #h65_4 oa.map2 run forceload query ~0 ~48
execute store success score #h65_5 oa.map2 run forceload query ~0 ~64
execute store success score #h65_6 oa.map2 run forceload query ~16 ~38
execute store success score #h65_7 oa.map2 run forceload query ~16 ~48
execute store success score #h65_8 oa.map2 run forceload query ~16 ~64
execute store success score #h65_9 oa.map2 run forceload query ~32 ~38
execute store success score #h65_10 oa.map2 run forceload query ~32 ~48
execute store success score #h65_11 oa.map2 run forceload query ~32 ~64
forceload add ~-2 ~38 ~37 ~77
forceload add ~-42 ~38 ~-3 ~77
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
