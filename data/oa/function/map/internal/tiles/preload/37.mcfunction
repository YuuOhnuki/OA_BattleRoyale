execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h38_0 oa.map2 run forceload query ~118 ~-82
execute store success score #h38_1 oa.map2 run forceload query ~118 ~-80
execute store success score #h38_2 oa.map2 run forceload query ~118 ~-64
execute store success score #h38_3 oa.map2 run forceload query ~118 ~-48
execute store success score #h38_4 oa.map2 run forceload query ~128 ~-82
execute store success score #h38_5 oa.map2 run forceload query ~128 ~-80
execute store success score #h38_6 oa.map2 run forceload query ~128 ~-64
execute store success score #h38_7 oa.map2 run forceload query ~128 ~-48
execute store success score #h38_8 oa.map2 run forceload query ~144 ~-82
execute store success score #h38_9 oa.map2 run forceload query ~144 ~-80
execute store success score #h38_10 oa.map2 run forceload query ~144 ~-64
execute store success score #h38_11 oa.map2 run forceload query ~144 ~-48
forceload add ~118 ~-82 ~157 ~-43
forceload add ~78 ~-82 ~117 ~-43
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
