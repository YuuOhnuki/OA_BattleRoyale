execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h70_0 oa.map2 run forceload query ~-202 ~78
execute store success score #h70_1 oa.map2 run forceload query ~-202 ~80
execute store success score #h70_2 oa.map2 run forceload query ~-202 ~96
execute store success score #h70_3 oa.map2 run forceload query ~-202 ~112
execute store success score #h70_4 oa.map2 run forceload query ~-192 ~78
execute store success score #h70_5 oa.map2 run forceload query ~-192 ~80
execute store success score #h70_6 oa.map2 run forceload query ~-192 ~96
execute store success score #h70_7 oa.map2 run forceload query ~-192 ~112
execute store success score #h70_8 oa.map2 run forceload query ~-176 ~78
execute store success score #h70_9 oa.map2 run forceload query ~-176 ~80
execute store success score #h70_10 oa.map2 run forceload query ~-176 ~96
execute store success score #h70_11 oa.map2 run forceload query ~-176 ~112
forceload add ~-202 ~78 ~-163 ~117
forceload add ~158 ~38 ~202 ~77
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
