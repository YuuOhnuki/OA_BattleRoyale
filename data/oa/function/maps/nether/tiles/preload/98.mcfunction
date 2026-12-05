execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h99_0 oa.map2 run forceload query ~158 ~158
execute store success score #h99_1 oa.map2 run forceload query ~158 ~160
execute store success score #h99_2 oa.map2 run forceload query ~158 ~176
execute store success score #h99_3 oa.map2 run forceload query ~158 ~192
execute store success score #h99_4 oa.map2 run forceload query ~160 ~158
execute store success score #h99_5 oa.map2 run forceload query ~160 ~160
execute store success score #h99_6 oa.map2 run forceload query ~160 ~176
execute store success score #h99_7 oa.map2 run forceload query ~160 ~192
execute store success score #h99_8 oa.map2 run forceload query ~176 ~158
execute store success score #h99_9 oa.map2 run forceload query ~176 ~160
execute store success score #h99_10 oa.map2 run forceload query ~176 ~176
execute store success score #h99_11 oa.map2 run forceload query ~176 ~192
execute store success score #h99_12 oa.map2 run forceload query ~192 ~158
execute store success score #h99_13 oa.map2 run forceload query ~192 ~160
execute store success score #h99_14 oa.map2 run forceload query ~192 ~176
execute store success score #h99_15 oa.map2 run forceload query ~192 ~192
forceload add ~158 ~158 ~202 ~202
forceload add ~118 ~158 ~157 ~202
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
