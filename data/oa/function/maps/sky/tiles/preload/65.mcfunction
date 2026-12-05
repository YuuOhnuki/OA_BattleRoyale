execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h66_0 oa.map2 run forceload query ~38 ~38
execute store success score #h66_1 oa.map2 run forceload query ~38 ~48
execute store success score #h66_2 oa.map2 run forceload query ~38 ~64
execute store success score #h66_3 oa.map2 run forceload query ~48 ~38
execute store success score #h66_4 oa.map2 run forceload query ~48 ~48
execute store success score #h66_5 oa.map2 run forceload query ~48 ~64
execute store success score #h66_6 oa.map2 run forceload query ~64 ~38
execute store success score #h66_7 oa.map2 run forceload query ~64 ~48
execute store success score #h66_8 oa.map2 run forceload query ~64 ~64
forceload add ~38 ~38 ~77 ~77
forceload add ~-2 ~38 ~37 ~77
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
