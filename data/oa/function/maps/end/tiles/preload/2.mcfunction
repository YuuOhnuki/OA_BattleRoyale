execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h3_0 oa.map2 run forceload query ~-82 ~-202
execute store success score #h3_1 oa.map2 run forceload query ~-82 ~-192
execute store success score #h3_2 oa.map2 run forceload query ~-82 ~-176
execute store success score #h3_3 oa.map2 run forceload query ~-80 ~-202
execute store success score #h3_4 oa.map2 run forceload query ~-80 ~-192
execute store success score #h3_5 oa.map2 run forceload query ~-80 ~-176
execute store success score #h3_6 oa.map2 run forceload query ~-64 ~-202
execute store success score #h3_7 oa.map2 run forceload query ~-64 ~-192
execute store success score #h3_8 oa.map2 run forceload query ~-64 ~-176
execute store success score #h3_9 oa.map2 run forceload query ~-48 ~-202
execute store success score #h3_10 oa.map2 run forceload query ~-48 ~-192
execute store success score #h3_11 oa.map2 run forceload query ~-48 ~-176
forceload add ~-82 ~-202 ~-43 ~-163
forceload add ~-122 ~-202 ~-83 ~-163
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
