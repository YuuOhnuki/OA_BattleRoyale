execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h43_0 oa.map2 run forceload query ~-82 ~-42
execute store success score #h43_1 oa.map2 run forceload query ~-82 ~-32
execute store success score #h43_2 oa.map2 run forceload query ~-82 ~-16
execute store success score #h43_3 oa.map2 run forceload query ~-80 ~-42
execute store success score #h43_4 oa.map2 run forceload query ~-80 ~-32
execute store success score #h43_5 oa.map2 run forceload query ~-80 ~-16
execute store success score #h43_6 oa.map2 run forceload query ~-64 ~-42
execute store success score #h43_7 oa.map2 run forceload query ~-64 ~-32
execute store success score #h43_8 oa.map2 run forceload query ~-64 ~-16
execute store success score #h43_9 oa.map2 run forceload query ~-48 ~-42
execute store success score #h43_10 oa.map2 run forceload query ~-48 ~-32
execute store success score #h43_11 oa.map2 run forceload query ~-48 ~-16
forceload add ~-82 ~-42 ~-43 ~-3
forceload add ~-122 ~-42 ~-83 ~-3
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
