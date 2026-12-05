execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h16_0 oa.map2 run forceload query ~38 ~-162
execute store success score #h16_1 oa.map2 run forceload query ~38 ~-160
execute store success score #h16_2 oa.map2 run forceload query ~38 ~-144
execute store success score #h16_3 oa.map2 run forceload query ~38 ~-128
execute store success score #h16_4 oa.map2 run forceload query ~48 ~-162
execute store success score #h16_5 oa.map2 run forceload query ~48 ~-160
execute store success score #h16_6 oa.map2 run forceload query ~48 ~-144
execute store success score #h16_7 oa.map2 run forceload query ~48 ~-128
execute store success score #h16_8 oa.map2 run forceload query ~64 ~-162
execute store success score #h16_9 oa.map2 run forceload query ~64 ~-160
execute store success score #h16_10 oa.map2 run forceload query ~64 ~-144
execute store success score #h16_11 oa.map2 run forceload query ~64 ~-128
forceload add ~38 ~-162 ~77 ~-123
forceload add ~-2 ~-162 ~37 ~-123
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
