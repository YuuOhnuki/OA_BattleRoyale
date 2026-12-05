execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h73_0 oa.map2 run forceload query ~-82 ~78
execute store success score #h73_1 oa.map2 run forceload query ~-82 ~80
execute store success score #h73_2 oa.map2 run forceload query ~-82 ~96
execute store success score #h73_3 oa.map2 run forceload query ~-82 ~112
execute store success score #h73_4 oa.map2 run forceload query ~-80 ~78
execute store success score #h73_5 oa.map2 run forceload query ~-80 ~80
execute store success score #h73_6 oa.map2 run forceload query ~-80 ~96
execute store success score #h73_7 oa.map2 run forceload query ~-80 ~112
execute store success score #h73_8 oa.map2 run forceload query ~-64 ~78
execute store success score #h73_9 oa.map2 run forceload query ~-64 ~80
execute store success score #h73_10 oa.map2 run forceload query ~-64 ~96
execute store success score #h73_11 oa.map2 run forceload query ~-64 ~112
execute store success score #h73_12 oa.map2 run forceload query ~-48 ~78
execute store success score #h73_13 oa.map2 run forceload query ~-48 ~80
execute store success score #h73_14 oa.map2 run forceload query ~-48 ~96
execute store success score #h73_15 oa.map2 run forceload query ~-48 ~112
forceload add ~-82 ~78 ~-43 ~117
forceload add ~-122 ~78 ~-83 ~117
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
