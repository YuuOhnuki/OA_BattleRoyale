execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h5_0 oa.map2 run forceload query ~-2 ~-202
execute store success score #h5_1 oa.map2 run forceload query ~-2 ~-192
execute store success score #h5_2 oa.map2 run forceload query ~-2 ~-176
execute store success score #h5_3 oa.map2 run forceload query ~0 ~-202
execute store success score #h5_4 oa.map2 run forceload query ~0 ~-192
execute store success score #h5_5 oa.map2 run forceload query ~0 ~-176
execute store success score #h5_6 oa.map2 run forceload query ~16 ~-202
execute store success score #h5_7 oa.map2 run forceload query ~16 ~-192
execute store success score #h5_8 oa.map2 run forceload query ~16 ~-176
execute store success score #h5_9 oa.map2 run forceload query ~32 ~-202
execute store success score #h5_10 oa.map2 run forceload query ~32 ~-192
execute store success score #h5_11 oa.map2 run forceload query ~32 ~-176
forceload add ~-2 ~-202 ~37 ~-163
forceload add ~-42 ~-202 ~-3 ~-163
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
