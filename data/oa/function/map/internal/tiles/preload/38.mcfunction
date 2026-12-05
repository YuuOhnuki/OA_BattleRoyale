execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h39_0 oa.map2 run forceload query ~158 ~-82
execute store success score #h39_1 oa.map2 run forceload query ~158 ~-80
execute store success score #h39_2 oa.map2 run forceload query ~158 ~-64
execute store success score #h39_3 oa.map2 run forceload query ~158 ~-48
execute store success score #h39_4 oa.map2 run forceload query ~160 ~-82
execute store success score #h39_5 oa.map2 run forceload query ~160 ~-80
execute store success score #h39_6 oa.map2 run forceload query ~160 ~-64
execute store success score #h39_7 oa.map2 run forceload query ~160 ~-48
execute store success score #h39_8 oa.map2 run forceload query ~176 ~-82
execute store success score #h39_9 oa.map2 run forceload query ~176 ~-80
execute store success score #h39_10 oa.map2 run forceload query ~176 ~-64
execute store success score #h39_11 oa.map2 run forceload query ~176 ~-48
execute store success score #h39_12 oa.map2 run forceload query ~192 ~-82
execute store success score #h39_13 oa.map2 run forceload query ~192 ~-80
execute store success score #h39_14 oa.map2 run forceload query ~192 ~-64
execute store success score #h39_15 oa.map2 run forceload query ~192 ~-48
forceload add ~158 ~-82 ~202 ~-43
forceload add ~118 ~-82 ~157 ~-43
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
