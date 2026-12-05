execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h29_0 oa.map2 run forceload query ~158 ~-122
execute store success score #h29_1 oa.map2 run forceload query ~158 ~-112
execute store success score #h29_2 oa.map2 run forceload query ~158 ~-96
execute store success score #h29_3 oa.map2 run forceload query ~160 ~-122
execute store success score #h29_4 oa.map2 run forceload query ~160 ~-112
execute store success score #h29_5 oa.map2 run forceload query ~160 ~-96
execute store success score #h29_6 oa.map2 run forceload query ~176 ~-122
execute store success score #h29_7 oa.map2 run forceload query ~176 ~-112
execute store success score #h29_8 oa.map2 run forceload query ~176 ~-96
execute store success score #h29_9 oa.map2 run forceload query ~192 ~-122
execute store success score #h29_10 oa.map2 run forceload query ~192 ~-112
execute store success score #h29_11 oa.map2 run forceload query ~192 ~-96
forceload add ~158 ~-122 ~202 ~-83
forceload add ~118 ~-122 ~157 ~-83
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
