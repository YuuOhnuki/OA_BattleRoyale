execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h83_0 oa.map2 run forceload query ~-82 ~118
execute store success score #h83_1 oa.map2 run forceload query ~-82 ~128
execute store success score #h83_2 oa.map2 run forceload query ~-82 ~144
execute store success score #h83_3 oa.map2 run forceload query ~-80 ~118
execute store success score #h83_4 oa.map2 run forceload query ~-80 ~128
execute store success score #h83_5 oa.map2 run forceload query ~-80 ~144
execute store success score #h83_6 oa.map2 run forceload query ~-64 ~118
execute store success score #h83_7 oa.map2 run forceload query ~-64 ~128
execute store success score #h83_8 oa.map2 run forceload query ~-64 ~144
execute store success score #h83_9 oa.map2 run forceload query ~-48 ~118
execute store success score #h83_10 oa.map2 run forceload query ~-48 ~128
execute store success score #h83_11 oa.map2 run forceload query ~-48 ~144
forceload add ~-82 ~118 ~-43 ~157
forceload add ~-122 ~118 ~-83 ~157
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
