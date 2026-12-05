execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h93_0 oa.map2 run forceload query ~-82 ~158
execute store success score #h93_1 oa.map2 run forceload query ~-82 ~160
execute store success score #h93_2 oa.map2 run forceload query ~-82 ~176
execute store success score #h93_3 oa.map2 run forceload query ~-82 ~192
execute store success score #h93_4 oa.map2 run forceload query ~-80 ~158
execute store success score #h93_5 oa.map2 run forceload query ~-80 ~160
execute store success score #h93_6 oa.map2 run forceload query ~-80 ~176
execute store success score #h93_7 oa.map2 run forceload query ~-80 ~192
execute store success score #h93_8 oa.map2 run forceload query ~-64 ~158
execute store success score #h93_9 oa.map2 run forceload query ~-64 ~160
execute store success score #h93_10 oa.map2 run forceload query ~-64 ~176
execute store success score #h93_11 oa.map2 run forceload query ~-64 ~192
execute store success score #h93_12 oa.map2 run forceload query ~-48 ~158
execute store success score #h93_13 oa.map2 run forceload query ~-48 ~160
execute store success score #h93_14 oa.map2 run forceload query ~-48 ~176
execute store success score #h93_15 oa.map2 run forceload query ~-48 ~192
forceload add ~-82 ~158 ~-43 ~202
forceload add ~-122 ~158 ~-83 ~202
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
