execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h61_0 oa.map2 run forceload query ~-162 ~38
execute store success score #h61_1 oa.map2 run forceload query ~-162 ~48
execute store success score #h61_2 oa.map2 run forceload query ~-162 ~64
execute store success score #h61_3 oa.map2 run forceload query ~-160 ~38
execute store success score #h61_4 oa.map2 run forceload query ~-160 ~48
execute store success score #h61_5 oa.map2 run forceload query ~-160 ~64
execute store success score #h61_6 oa.map2 run forceload query ~-144 ~38
execute store success score #h61_7 oa.map2 run forceload query ~-144 ~48
execute store success score #h61_8 oa.map2 run forceload query ~-144 ~64
execute store success score #h61_9 oa.map2 run forceload query ~-128 ~38
execute store success score #h61_10 oa.map2 run forceload query ~-128 ~48
execute store success score #h61_11 oa.map2 run forceload query ~-128 ~64
forceload add ~-162 ~38 ~-123 ~77
forceload add ~-202 ~38 ~-163 ~77
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
