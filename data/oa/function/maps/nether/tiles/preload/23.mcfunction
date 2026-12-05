execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h24_0 oa.map2 run forceload query ~-42 ~-122
execute store success score #h24_1 oa.map2 run forceload query ~-42 ~-112
execute store success score #h24_2 oa.map2 run forceload query ~-42 ~-96
execute store success score #h24_3 oa.map2 run forceload query ~-32 ~-122
execute store success score #h24_4 oa.map2 run forceload query ~-32 ~-112
execute store success score #h24_5 oa.map2 run forceload query ~-32 ~-96
execute store success score #h24_6 oa.map2 run forceload query ~-16 ~-122
execute store success score #h24_7 oa.map2 run forceload query ~-16 ~-112
execute store success score #h24_8 oa.map2 run forceload query ~-16 ~-96
forceload add ~-42 ~-122 ~-3 ~-83
forceload add ~-82 ~-122 ~-43 ~-83
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
