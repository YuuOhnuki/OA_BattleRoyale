execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h59_0 oa.map2 run forceload query ~158 ~-2
execute store success score #h59_1 oa.map2 run forceload query ~158 ~0
execute store success score #h59_2 oa.map2 run forceload query ~158 ~16
execute store success score #h59_3 oa.map2 run forceload query ~158 ~32
execute store success score #h59_4 oa.map2 run forceload query ~160 ~-2
execute store success score #h59_5 oa.map2 run forceload query ~160 ~0
execute store success score #h59_6 oa.map2 run forceload query ~160 ~16
execute store success score #h59_7 oa.map2 run forceload query ~160 ~32
execute store success score #h59_8 oa.map2 run forceload query ~176 ~-2
execute store success score #h59_9 oa.map2 run forceload query ~176 ~0
execute store success score #h59_10 oa.map2 run forceload query ~176 ~16
execute store success score #h59_11 oa.map2 run forceload query ~176 ~32
execute store success score #h59_12 oa.map2 run forceload query ~192 ~-2
execute store success score #h59_13 oa.map2 run forceload query ~192 ~0
execute store success score #h59_14 oa.map2 run forceload query ~192 ~16
execute store success score #h59_15 oa.map2 run forceload query ~192 ~32
forceload add ~158 ~-2 ~202 ~37
forceload add ~118 ~-2 ~157 ~37
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
