execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h4_0 oa.map2 run forceload query ~-42 ~-202
execute store success score #h4_1 oa.map2 run forceload query ~-42 ~-192
execute store success score #h4_2 oa.map2 run forceload query ~-42 ~-176
execute store success score #h4_3 oa.map2 run forceload query ~-32 ~-202
execute store success score #h4_4 oa.map2 run forceload query ~-32 ~-192
execute store success score #h4_5 oa.map2 run forceload query ~-32 ~-176
execute store success score #h4_6 oa.map2 run forceload query ~-16 ~-202
execute store success score #h4_7 oa.map2 run forceload query ~-16 ~-192
execute store success score #h4_8 oa.map2 run forceload query ~-16 ~-176
forceload add ~-42 ~-202 ~-3 ~-163
forceload add ~-82 ~-202 ~-43 ~-163
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
