execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h2_0 oa.map2 run forceload query ~-122 ~-202
execute store success score #h2_1 oa.map2 run forceload query ~-122 ~-192
execute store success score #h2_2 oa.map2 run forceload query ~-122 ~-176
execute store success score #h2_3 oa.map2 run forceload query ~-112 ~-202
execute store success score #h2_4 oa.map2 run forceload query ~-112 ~-192
execute store success score #h2_5 oa.map2 run forceload query ~-112 ~-176
execute store success score #h2_6 oa.map2 run forceload query ~-96 ~-202
execute store success score #h2_7 oa.map2 run forceload query ~-96 ~-192
execute store success score #h2_8 oa.map2 run forceload query ~-96 ~-176
forceload add ~-122 ~-202 ~-83 ~-163
forceload add ~-162 ~-202 ~-123 ~-163
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
