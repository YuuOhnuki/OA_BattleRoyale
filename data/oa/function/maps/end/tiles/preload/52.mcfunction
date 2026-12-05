execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h53_0 oa.map2 run forceload query ~-82 ~-2
execute store success score #h53_1 oa.map2 run forceload query ~-82 ~0
execute store success score #h53_2 oa.map2 run forceload query ~-82 ~16
execute store success score #h53_3 oa.map2 run forceload query ~-82 ~32
execute store success score #h53_4 oa.map2 run forceload query ~-80 ~-2
execute store success score #h53_5 oa.map2 run forceload query ~-80 ~0
execute store success score #h53_6 oa.map2 run forceload query ~-80 ~16
execute store success score #h53_7 oa.map2 run forceload query ~-80 ~32
execute store success score #h53_8 oa.map2 run forceload query ~-64 ~-2
execute store success score #h53_9 oa.map2 run forceload query ~-64 ~0
execute store success score #h53_10 oa.map2 run forceload query ~-64 ~16
execute store success score #h53_11 oa.map2 run forceload query ~-64 ~32
execute store success score #h53_12 oa.map2 run forceload query ~-48 ~-2
execute store success score #h53_13 oa.map2 run forceload query ~-48 ~0
execute store success score #h53_14 oa.map2 run forceload query ~-48 ~16
execute store success score #h53_15 oa.map2 run forceload query ~-48 ~32
forceload add ~-82 ~-2 ~-43 ~37
forceload add ~-122 ~-2 ~-83 ~37
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
