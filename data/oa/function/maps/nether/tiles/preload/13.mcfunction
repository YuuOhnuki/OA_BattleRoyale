execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h14_0 oa.map2 run forceload query ~-42 ~-162
execute store success score #h14_1 oa.map2 run forceload query ~-42 ~-160
execute store success score #h14_2 oa.map2 run forceload query ~-42 ~-144
execute store success score #h14_3 oa.map2 run forceload query ~-42 ~-128
execute store success score #h14_4 oa.map2 run forceload query ~-32 ~-162
execute store success score #h14_5 oa.map2 run forceload query ~-32 ~-160
execute store success score #h14_6 oa.map2 run forceload query ~-32 ~-144
execute store success score #h14_7 oa.map2 run forceload query ~-32 ~-128
execute store success score #h14_8 oa.map2 run forceload query ~-16 ~-162
execute store success score #h14_9 oa.map2 run forceload query ~-16 ~-160
execute store success score #h14_10 oa.map2 run forceload query ~-16 ~-144
execute store success score #h14_11 oa.map2 run forceload query ~-16 ~-128
forceload add ~-42 ~-162 ~-3 ~-123
forceload add ~-82 ~-162 ~-43 ~-123
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
