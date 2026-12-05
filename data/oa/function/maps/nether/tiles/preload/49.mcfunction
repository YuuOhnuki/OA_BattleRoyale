execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h50_0 oa.map2 run forceload query ~-202 ~-2
execute store success score #h50_1 oa.map2 run forceload query ~-202 ~0
execute store success score #h50_2 oa.map2 run forceload query ~-202 ~16
execute store success score #h50_3 oa.map2 run forceload query ~-202 ~32
execute store success score #h50_4 oa.map2 run forceload query ~-192 ~-2
execute store success score #h50_5 oa.map2 run forceload query ~-192 ~0
execute store success score #h50_6 oa.map2 run forceload query ~-192 ~16
execute store success score #h50_7 oa.map2 run forceload query ~-192 ~32
execute store success score #h50_8 oa.map2 run forceload query ~-176 ~-2
execute store success score #h50_9 oa.map2 run forceload query ~-176 ~0
execute store success score #h50_10 oa.map2 run forceload query ~-176 ~16
execute store success score #h50_11 oa.map2 run forceload query ~-176 ~32
forceload add ~-202 ~-2 ~-163 ~37
forceload add ~158 ~-42 ~202 ~-3
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
