execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h27_0 oa.map2 run forceload query ~78 ~-122
execute store success score #h27_1 oa.map2 run forceload query ~78 ~-112
execute store success score #h27_2 oa.map2 run forceload query ~78 ~-96
execute store success score #h27_3 oa.map2 run forceload query ~80 ~-122
execute store success score #h27_4 oa.map2 run forceload query ~80 ~-112
execute store success score #h27_5 oa.map2 run forceload query ~80 ~-96
execute store success score #h27_6 oa.map2 run forceload query ~96 ~-122
execute store success score #h27_7 oa.map2 run forceload query ~96 ~-112
execute store success score #h27_8 oa.map2 run forceload query ~96 ~-96
execute store success score #h27_9 oa.map2 run forceload query ~112 ~-122
execute store success score #h27_10 oa.map2 run forceload query ~112 ~-112
execute store success score #h27_11 oa.map2 run forceload query ~112 ~-96
forceload add ~78 ~-122 ~117 ~-83
forceload add ~38 ~-122 ~77 ~-83
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
