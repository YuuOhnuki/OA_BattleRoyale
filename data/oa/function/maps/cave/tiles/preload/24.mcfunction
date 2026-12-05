execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h25_0 oa.map2 run forceload query ~-2 ~-122
execute store success score #h25_1 oa.map2 run forceload query ~-2 ~-112
execute store success score #h25_2 oa.map2 run forceload query ~-2 ~-96
execute store success score #h25_3 oa.map2 run forceload query ~0 ~-122
execute store success score #h25_4 oa.map2 run forceload query ~0 ~-112
execute store success score #h25_5 oa.map2 run forceload query ~0 ~-96
execute store success score #h25_6 oa.map2 run forceload query ~16 ~-122
execute store success score #h25_7 oa.map2 run forceload query ~16 ~-112
execute store success score #h25_8 oa.map2 run forceload query ~16 ~-96
execute store success score #h25_9 oa.map2 run forceload query ~32 ~-122
execute store success score #h25_10 oa.map2 run forceload query ~32 ~-112
execute store success score #h25_11 oa.map2 run forceload query ~32 ~-96
forceload add ~-2 ~-122 ~37 ~-83
forceload add ~-42 ~-122 ~-3 ~-83
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
