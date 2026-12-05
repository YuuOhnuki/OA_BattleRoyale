execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h49_0 oa.map2 run forceload query ~158 ~-42
execute store success score #h49_1 oa.map2 run forceload query ~158 ~-32
execute store success score #h49_2 oa.map2 run forceload query ~158 ~-16
execute store success score #h49_3 oa.map2 run forceload query ~160 ~-42
execute store success score #h49_4 oa.map2 run forceload query ~160 ~-32
execute store success score #h49_5 oa.map2 run forceload query ~160 ~-16
execute store success score #h49_6 oa.map2 run forceload query ~176 ~-42
execute store success score #h49_7 oa.map2 run forceload query ~176 ~-32
execute store success score #h49_8 oa.map2 run forceload query ~176 ~-16
execute store success score #h49_9 oa.map2 run forceload query ~192 ~-42
execute store success score #h49_10 oa.map2 run forceload query ~192 ~-32
execute store success score #h49_11 oa.map2 run forceload query ~192 ~-16
forceload add ~158 ~-42 ~202 ~-3
forceload add ~118 ~-42 ~157 ~-3
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
