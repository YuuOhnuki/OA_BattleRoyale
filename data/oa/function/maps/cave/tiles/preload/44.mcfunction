execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h45_0 oa.map2 run forceload query ~-2 ~-42
execute store success score #h45_1 oa.map2 run forceload query ~-2 ~-32
execute store success score #h45_2 oa.map2 run forceload query ~-2 ~-16
execute store success score #h45_3 oa.map2 run forceload query ~0 ~-42
execute store success score #h45_4 oa.map2 run forceload query ~0 ~-32
execute store success score #h45_5 oa.map2 run forceload query ~0 ~-16
execute store success score #h45_6 oa.map2 run forceload query ~16 ~-42
execute store success score #h45_7 oa.map2 run forceload query ~16 ~-32
execute store success score #h45_8 oa.map2 run forceload query ~16 ~-16
execute store success score #h45_9 oa.map2 run forceload query ~32 ~-42
execute store success score #h45_10 oa.map2 run forceload query ~32 ~-32
execute store success score #h45_11 oa.map2 run forceload query ~32 ~-16
forceload add ~-2 ~-42 ~37 ~-3
forceload add ~-42 ~-42 ~-3 ~-3
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
