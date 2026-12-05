execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h32_0 oa.map2 run forceload query ~-122 ~-82
execute store success score #h32_1 oa.map2 run forceload query ~-122 ~-80
execute store success score #h32_2 oa.map2 run forceload query ~-122 ~-64
execute store success score #h32_3 oa.map2 run forceload query ~-122 ~-48
execute store success score #h32_4 oa.map2 run forceload query ~-112 ~-82
execute store success score #h32_5 oa.map2 run forceload query ~-112 ~-80
execute store success score #h32_6 oa.map2 run forceload query ~-112 ~-64
execute store success score #h32_7 oa.map2 run forceload query ~-112 ~-48
execute store success score #h32_8 oa.map2 run forceload query ~-96 ~-82
execute store success score #h32_9 oa.map2 run forceload query ~-96 ~-80
execute store success score #h32_10 oa.map2 run forceload query ~-96 ~-64
execute store success score #h32_11 oa.map2 run forceload query ~-96 ~-48
forceload add ~-122 ~-82 ~-83 ~-43
forceload add ~-162 ~-82 ~-123 ~-43
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
