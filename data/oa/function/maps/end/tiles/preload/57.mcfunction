execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h58_0 oa.map2 run forceload query ~118 ~-2
execute store success score #h58_1 oa.map2 run forceload query ~118 ~0
execute store success score #h58_2 oa.map2 run forceload query ~118 ~16
execute store success score #h58_3 oa.map2 run forceload query ~118 ~32
execute store success score #h58_4 oa.map2 run forceload query ~128 ~-2
execute store success score #h58_5 oa.map2 run forceload query ~128 ~0
execute store success score #h58_6 oa.map2 run forceload query ~128 ~16
execute store success score #h58_7 oa.map2 run forceload query ~128 ~32
execute store success score #h58_8 oa.map2 run forceload query ~144 ~-2
execute store success score #h58_9 oa.map2 run forceload query ~144 ~0
execute store success score #h58_10 oa.map2 run forceload query ~144 ~16
execute store success score #h58_11 oa.map2 run forceload query ~144 ~32
forceload add ~118 ~-2 ~157 ~37
forceload add ~78 ~-2 ~117 ~37
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
