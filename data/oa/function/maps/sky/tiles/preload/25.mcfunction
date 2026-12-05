execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h26_0 oa.map2 run forceload query ~38 ~-122
execute store success score #h26_1 oa.map2 run forceload query ~38 ~-112
execute store success score #h26_2 oa.map2 run forceload query ~38 ~-96
execute store success score #h26_3 oa.map2 run forceload query ~48 ~-122
execute store success score #h26_4 oa.map2 run forceload query ~48 ~-112
execute store success score #h26_5 oa.map2 run forceload query ~48 ~-96
execute store success score #h26_6 oa.map2 run forceload query ~64 ~-122
execute store success score #h26_7 oa.map2 run forceload query ~64 ~-112
execute store success score #h26_8 oa.map2 run forceload query ~64 ~-96
forceload add ~38 ~-122 ~77 ~-83
forceload add ~-2 ~-122 ~37 ~-83
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
