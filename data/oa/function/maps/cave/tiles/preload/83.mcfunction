execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h84_0 oa.map2 run forceload query ~-42 ~118
execute store success score #h84_1 oa.map2 run forceload query ~-42 ~128
execute store success score #h84_2 oa.map2 run forceload query ~-42 ~144
execute store success score #h84_3 oa.map2 run forceload query ~-32 ~118
execute store success score #h84_4 oa.map2 run forceload query ~-32 ~128
execute store success score #h84_5 oa.map2 run forceload query ~-32 ~144
execute store success score #h84_6 oa.map2 run forceload query ~-16 ~118
execute store success score #h84_7 oa.map2 run forceload query ~-16 ~128
execute store success score #h84_8 oa.map2 run forceload query ~-16 ~144
forceload add ~-42 ~118 ~-3 ~157
forceload add ~-82 ~118 ~-43 ~157
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
