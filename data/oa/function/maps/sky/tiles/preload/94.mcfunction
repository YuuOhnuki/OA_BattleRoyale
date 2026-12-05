execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h95_0 oa.map2 run forceload query ~-2 ~158
execute store success score #h95_1 oa.map2 run forceload query ~-2 ~160
execute store success score #h95_2 oa.map2 run forceload query ~-2 ~176
execute store success score #h95_3 oa.map2 run forceload query ~-2 ~192
execute store success score #h95_4 oa.map2 run forceload query ~0 ~158
execute store success score #h95_5 oa.map2 run forceload query ~0 ~160
execute store success score #h95_6 oa.map2 run forceload query ~0 ~176
execute store success score #h95_7 oa.map2 run forceload query ~0 ~192
execute store success score #h95_8 oa.map2 run forceload query ~16 ~158
execute store success score #h95_9 oa.map2 run forceload query ~16 ~160
execute store success score #h95_10 oa.map2 run forceload query ~16 ~176
execute store success score #h95_11 oa.map2 run forceload query ~16 ~192
execute store success score #h95_12 oa.map2 run forceload query ~32 ~158
execute store success score #h95_13 oa.map2 run forceload query ~32 ~160
execute store success score #h95_14 oa.map2 run forceload query ~32 ~176
execute store success score #h95_15 oa.map2 run forceload query ~32 ~192
forceload add ~-2 ~158 ~37 ~202
forceload add ~-42 ~158 ~-3 ~202
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
