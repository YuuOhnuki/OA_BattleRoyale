execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h42_0 oa.map2 run forceload query ~-122 ~-42
execute store success score #h42_1 oa.map2 run forceload query ~-122 ~-32
execute store success score #h42_2 oa.map2 run forceload query ~-122 ~-16
execute store success score #h42_3 oa.map2 run forceload query ~-112 ~-42
execute store success score #h42_4 oa.map2 run forceload query ~-112 ~-32
execute store success score #h42_5 oa.map2 run forceload query ~-112 ~-16
execute store success score #h42_6 oa.map2 run forceload query ~-96 ~-42
execute store success score #h42_7 oa.map2 run forceload query ~-96 ~-32
execute store success score #h42_8 oa.map2 run forceload query ~-96 ~-16
forceload add ~-122 ~-42 ~-83 ~-3
forceload add ~-162 ~-42 ~-123 ~-3
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
