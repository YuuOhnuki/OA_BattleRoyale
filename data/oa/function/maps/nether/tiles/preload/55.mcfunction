execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h56_0 oa.map2 run forceload query ~38 ~-2
execute store success score #h56_1 oa.map2 run forceload query ~38 ~0
execute store success score #h56_2 oa.map2 run forceload query ~38 ~16
execute store success score #h56_3 oa.map2 run forceload query ~38 ~32
execute store success score #h56_4 oa.map2 run forceload query ~48 ~-2
execute store success score #h56_5 oa.map2 run forceload query ~48 ~0
execute store success score #h56_6 oa.map2 run forceload query ~48 ~16
execute store success score #h56_7 oa.map2 run forceload query ~48 ~32
execute store success score #h56_8 oa.map2 run forceload query ~64 ~-2
execute store success score #h56_9 oa.map2 run forceload query ~64 ~0
execute store success score #h56_10 oa.map2 run forceload query ~64 ~16
execute store success score #h56_11 oa.map2 run forceload query ~64 ~32
forceload add ~38 ~-2 ~77 ~37
forceload add ~-2 ~-2 ~37 ~37
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
