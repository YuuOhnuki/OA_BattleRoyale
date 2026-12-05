execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h30_0 oa.map2 run forceload query ~-202 ~-82
execute store success score #h30_1 oa.map2 run forceload query ~-202 ~-80
execute store success score #h30_2 oa.map2 run forceload query ~-202 ~-64
execute store success score #h30_3 oa.map2 run forceload query ~-202 ~-48
execute store success score #h30_4 oa.map2 run forceload query ~-192 ~-82
execute store success score #h30_5 oa.map2 run forceload query ~-192 ~-80
execute store success score #h30_6 oa.map2 run forceload query ~-192 ~-64
execute store success score #h30_7 oa.map2 run forceload query ~-192 ~-48
execute store success score #h30_8 oa.map2 run forceload query ~-176 ~-82
execute store success score #h30_9 oa.map2 run forceload query ~-176 ~-80
execute store success score #h30_10 oa.map2 run forceload query ~-176 ~-64
execute store success score #h30_11 oa.map2 run forceload query ~-176 ~-48
forceload add ~-202 ~-82 ~-163 ~-43
forceload add ~158 ~-122 ~202 ~-83
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
