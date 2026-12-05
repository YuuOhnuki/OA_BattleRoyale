execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h28_0 oa.map2 run forceload query ~118 ~-122
execute store success score #h28_1 oa.map2 run forceload query ~118 ~-112
execute store success score #h28_2 oa.map2 run forceload query ~118 ~-96
execute store success score #h28_3 oa.map2 run forceload query ~128 ~-122
execute store success score #h28_4 oa.map2 run forceload query ~128 ~-112
execute store success score #h28_5 oa.map2 run forceload query ~128 ~-96
execute store success score #h28_6 oa.map2 run forceload query ~144 ~-122
execute store success score #h28_7 oa.map2 run forceload query ~144 ~-112
execute store success score #h28_8 oa.map2 run forceload query ~144 ~-96
forceload add ~118 ~-122 ~157 ~-83
forceload add ~78 ~-122 ~117 ~-83
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
