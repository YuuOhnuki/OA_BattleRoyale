execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h94_0 oa.map2 run forceload query ~-42 ~158
execute store success score #h94_1 oa.map2 run forceload query ~-42 ~160
execute store success score #h94_2 oa.map2 run forceload query ~-42 ~176
execute store success score #h94_3 oa.map2 run forceload query ~-42 ~192
execute store success score #h94_4 oa.map2 run forceload query ~-32 ~158
execute store success score #h94_5 oa.map2 run forceload query ~-32 ~160
execute store success score #h94_6 oa.map2 run forceload query ~-32 ~176
execute store success score #h94_7 oa.map2 run forceload query ~-32 ~192
execute store success score #h94_8 oa.map2 run forceload query ~-16 ~158
execute store success score #h94_9 oa.map2 run forceload query ~-16 ~160
execute store success score #h94_10 oa.map2 run forceload query ~-16 ~176
execute store success score #h94_11 oa.map2 run forceload query ~-16 ~192
forceload add ~-42 ~158 ~-3 ~202
forceload add ~-82 ~158 ~-43 ~202
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
