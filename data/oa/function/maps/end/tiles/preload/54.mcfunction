execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h55_0 oa.map2 run forceload query ~-2 ~-2
execute store success score #h55_1 oa.map2 run forceload query ~-2 ~0
execute store success score #h55_2 oa.map2 run forceload query ~-2 ~16
execute store success score #h55_3 oa.map2 run forceload query ~-2 ~32
execute store success score #h55_4 oa.map2 run forceload query ~0 ~-2
execute store success score #h55_5 oa.map2 run forceload query ~0 ~0
execute store success score #h55_6 oa.map2 run forceload query ~0 ~16
execute store success score #h55_7 oa.map2 run forceload query ~0 ~32
execute store success score #h55_8 oa.map2 run forceload query ~16 ~-2
execute store success score #h55_9 oa.map2 run forceload query ~16 ~0
execute store success score #h55_10 oa.map2 run forceload query ~16 ~16
execute store success score #h55_11 oa.map2 run forceload query ~16 ~32
execute store success score #h55_12 oa.map2 run forceload query ~32 ~-2
execute store success score #h55_13 oa.map2 run forceload query ~32 ~0
execute store success score #h55_14 oa.map2 run forceload query ~32 ~16
execute store success score #h55_15 oa.map2 run forceload query ~32 ~32
forceload add ~-2 ~-2 ~37 ~37
forceload add ~-42 ~-2 ~-3 ~37
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
