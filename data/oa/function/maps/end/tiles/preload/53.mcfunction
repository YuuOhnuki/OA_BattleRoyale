execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h54_0 oa.map2 run forceload query ~-42 ~-2
execute store success score #h54_1 oa.map2 run forceload query ~-42 ~0
execute store success score #h54_2 oa.map2 run forceload query ~-42 ~16
execute store success score #h54_3 oa.map2 run forceload query ~-42 ~32
execute store success score #h54_4 oa.map2 run forceload query ~-32 ~-2
execute store success score #h54_5 oa.map2 run forceload query ~-32 ~0
execute store success score #h54_6 oa.map2 run forceload query ~-32 ~16
execute store success score #h54_7 oa.map2 run forceload query ~-32 ~32
execute store success score #h54_8 oa.map2 run forceload query ~-16 ~-2
execute store success score #h54_9 oa.map2 run forceload query ~-16 ~0
execute store success score #h54_10 oa.map2 run forceload query ~-16 ~16
execute store success score #h54_11 oa.map2 run forceload query ~-16 ~32
forceload add ~-42 ~-2 ~-3 ~37
forceload add ~-82 ~-2 ~-43 ~37
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
