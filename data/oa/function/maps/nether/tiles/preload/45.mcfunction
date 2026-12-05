execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h46_0 oa.map2 run forceload query ~38 ~-42
execute store success score #h46_1 oa.map2 run forceload query ~38 ~-32
execute store success score #h46_2 oa.map2 run forceload query ~38 ~-16
execute store success score #h46_3 oa.map2 run forceload query ~48 ~-42
execute store success score #h46_4 oa.map2 run forceload query ~48 ~-32
execute store success score #h46_5 oa.map2 run forceload query ~48 ~-16
execute store success score #h46_6 oa.map2 run forceload query ~64 ~-42
execute store success score #h46_7 oa.map2 run forceload query ~64 ~-32
execute store success score #h46_8 oa.map2 run forceload query ~64 ~-16
forceload add ~38 ~-42 ~77 ~-3
forceload add ~-2 ~-42 ~37 ~-3
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
