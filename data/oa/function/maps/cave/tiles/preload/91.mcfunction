execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h92_0 oa.map2 run forceload query ~-122 ~158
execute store success score #h92_1 oa.map2 run forceload query ~-122 ~160
execute store success score #h92_2 oa.map2 run forceload query ~-122 ~176
execute store success score #h92_3 oa.map2 run forceload query ~-122 ~192
execute store success score #h92_4 oa.map2 run forceload query ~-112 ~158
execute store success score #h92_5 oa.map2 run forceload query ~-112 ~160
execute store success score #h92_6 oa.map2 run forceload query ~-112 ~176
execute store success score #h92_7 oa.map2 run forceload query ~-112 ~192
execute store success score #h92_8 oa.map2 run forceload query ~-96 ~158
execute store success score #h92_9 oa.map2 run forceload query ~-96 ~160
execute store success score #h92_10 oa.map2 run forceload query ~-96 ~176
execute store success score #h92_11 oa.map2 run forceload query ~-96 ~192
forceload add ~-122 ~158 ~-83 ~202
forceload add ~-162 ~158 ~-123 ~202
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
