execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h6_0 oa.map2 run forceload query ~38 ~-202
execute store success score #h6_1 oa.map2 run forceload query ~38 ~-192
execute store success score #h6_2 oa.map2 run forceload query ~38 ~-176
execute store success score #h6_3 oa.map2 run forceload query ~48 ~-202
execute store success score #h6_4 oa.map2 run forceload query ~48 ~-192
execute store success score #h6_5 oa.map2 run forceload query ~48 ~-176
execute store success score #h6_6 oa.map2 run forceload query ~64 ~-202
execute store success score #h6_7 oa.map2 run forceload query ~64 ~-192
execute store success score #h6_8 oa.map2 run forceload query ~64 ~-176
forceload add ~38 ~-202 ~77 ~-163
forceload add ~-2 ~-202 ~37 ~-163
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
