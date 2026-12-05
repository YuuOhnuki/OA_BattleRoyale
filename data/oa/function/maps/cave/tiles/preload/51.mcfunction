execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h52_0 oa.map2 run forceload query ~-122 ~-2
execute store success score #h52_1 oa.map2 run forceload query ~-122 ~0
execute store success score #h52_2 oa.map2 run forceload query ~-122 ~16
execute store success score #h52_3 oa.map2 run forceload query ~-122 ~32
execute store success score #h52_4 oa.map2 run forceload query ~-112 ~-2
execute store success score #h52_5 oa.map2 run forceload query ~-112 ~0
execute store success score #h52_6 oa.map2 run forceload query ~-112 ~16
execute store success score #h52_7 oa.map2 run forceload query ~-112 ~32
execute store success score #h52_8 oa.map2 run forceload query ~-96 ~-2
execute store success score #h52_9 oa.map2 run forceload query ~-96 ~0
execute store success score #h52_10 oa.map2 run forceload query ~-96 ~16
execute store success score #h52_11 oa.map2 run forceload query ~-96 ~32
forceload add ~-122 ~-2 ~-83 ~37
forceload add ~-162 ~-2 ~-123 ~37
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
