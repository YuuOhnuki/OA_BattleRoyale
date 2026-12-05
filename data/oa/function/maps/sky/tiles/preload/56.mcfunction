execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h57_0 oa.map2 run forceload query ~78 ~-2
execute store success score #h57_1 oa.map2 run forceload query ~78 ~0
execute store success score #h57_2 oa.map2 run forceload query ~78 ~16
execute store success score #h57_3 oa.map2 run forceload query ~78 ~32
execute store success score #h57_4 oa.map2 run forceload query ~80 ~-2
execute store success score #h57_5 oa.map2 run forceload query ~80 ~0
execute store success score #h57_6 oa.map2 run forceload query ~80 ~16
execute store success score #h57_7 oa.map2 run forceload query ~80 ~32
execute store success score #h57_8 oa.map2 run forceload query ~96 ~-2
execute store success score #h57_9 oa.map2 run forceload query ~96 ~0
execute store success score #h57_10 oa.map2 run forceload query ~96 ~16
execute store success score #h57_11 oa.map2 run forceload query ~96 ~32
execute store success score #h57_12 oa.map2 run forceload query ~112 ~-2
execute store success score #h57_13 oa.map2 run forceload query ~112 ~0
execute store success score #h57_14 oa.map2 run forceload query ~112 ~16
execute store success score #h57_15 oa.map2 run forceload query ~112 ~32
forceload add ~78 ~-2 ~117 ~37
forceload add ~38 ~-2 ~77 ~37
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
