execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h22_0 oa.map2 run forceload query ~-122 ~-122
execute store success score #h22_1 oa.map2 run forceload query ~-122 ~-112
execute store success score #h22_2 oa.map2 run forceload query ~-122 ~-96
execute store success score #h22_3 oa.map2 run forceload query ~-112 ~-122
execute store success score #h22_4 oa.map2 run forceload query ~-112 ~-112
execute store success score #h22_5 oa.map2 run forceload query ~-112 ~-96
execute store success score #h22_6 oa.map2 run forceload query ~-96 ~-122
execute store success score #h22_7 oa.map2 run forceload query ~-96 ~-112
execute store success score #h22_8 oa.map2 run forceload query ~-96 ~-96
forceload add ~-122 ~-122 ~-83 ~-83
forceload add ~-162 ~-122 ~-123 ~-83
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
