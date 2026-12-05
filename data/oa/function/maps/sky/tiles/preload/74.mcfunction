execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h75_0 oa.map2 run forceload query ~-2 ~78
execute store success score #h75_1 oa.map2 run forceload query ~-2 ~80
execute store success score #h75_2 oa.map2 run forceload query ~-2 ~96
execute store success score #h75_3 oa.map2 run forceload query ~-2 ~112
execute store success score #h75_4 oa.map2 run forceload query ~0 ~78
execute store success score #h75_5 oa.map2 run forceload query ~0 ~80
execute store success score #h75_6 oa.map2 run forceload query ~0 ~96
execute store success score #h75_7 oa.map2 run forceload query ~0 ~112
execute store success score #h75_8 oa.map2 run forceload query ~16 ~78
execute store success score #h75_9 oa.map2 run forceload query ~16 ~80
execute store success score #h75_10 oa.map2 run forceload query ~16 ~96
execute store success score #h75_11 oa.map2 run forceload query ~16 ~112
execute store success score #h75_12 oa.map2 run forceload query ~32 ~78
execute store success score #h75_13 oa.map2 run forceload query ~32 ~80
execute store success score #h75_14 oa.map2 run forceload query ~32 ~96
execute store success score #h75_15 oa.map2 run forceload query ~32 ~112
forceload add ~-2 ~78 ~37 ~117
forceload add ~-42 ~78 ~-3 ~117
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
