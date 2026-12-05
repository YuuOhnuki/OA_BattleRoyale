execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h15_0 oa.map2 run forceload query ~-2 ~-162
execute store success score #h15_1 oa.map2 run forceload query ~-2 ~-160
execute store success score #h15_2 oa.map2 run forceload query ~-2 ~-144
execute store success score #h15_3 oa.map2 run forceload query ~-2 ~-128
execute store success score #h15_4 oa.map2 run forceload query ~0 ~-162
execute store success score #h15_5 oa.map2 run forceload query ~0 ~-160
execute store success score #h15_6 oa.map2 run forceload query ~0 ~-144
execute store success score #h15_7 oa.map2 run forceload query ~0 ~-128
execute store success score #h15_8 oa.map2 run forceload query ~16 ~-162
execute store success score #h15_9 oa.map2 run forceload query ~16 ~-160
execute store success score #h15_10 oa.map2 run forceload query ~16 ~-144
execute store success score #h15_11 oa.map2 run forceload query ~16 ~-128
execute store success score #h15_12 oa.map2 run forceload query ~32 ~-162
execute store success score #h15_13 oa.map2 run forceload query ~32 ~-160
execute store success score #h15_14 oa.map2 run forceload query ~32 ~-144
execute store success score #h15_15 oa.map2 run forceload query ~32 ~-128
forceload add ~-2 ~-162 ~37 ~-123
forceload add ~-42 ~-162 ~-3 ~-123
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
