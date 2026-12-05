execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h62_0 oa.map2 run forceload query ~-122 ~38
execute store success score #h62_1 oa.map2 run forceload query ~-122 ~48
execute store success score #h62_2 oa.map2 run forceload query ~-122 ~64
execute store success score #h62_3 oa.map2 run forceload query ~-112 ~38
execute store success score #h62_4 oa.map2 run forceload query ~-112 ~48
execute store success score #h62_5 oa.map2 run forceload query ~-112 ~64
execute store success score #h62_6 oa.map2 run forceload query ~-96 ~38
execute store success score #h62_7 oa.map2 run forceload query ~-96 ~48
execute store success score #h62_8 oa.map2 run forceload query ~-96 ~64
forceload add ~-122 ~38 ~-83 ~77
forceload add ~-162 ~38 ~-123 ~77
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
