execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h74_0 oa.map2 run forceload query ~-42 ~78
execute store success score #h74_1 oa.map2 run forceload query ~-42 ~80
execute store success score #h74_2 oa.map2 run forceload query ~-42 ~96
execute store success score #h74_3 oa.map2 run forceload query ~-42 ~112
execute store success score #h74_4 oa.map2 run forceload query ~-32 ~78
execute store success score #h74_5 oa.map2 run forceload query ~-32 ~80
execute store success score #h74_6 oa.map2 run forceload query ~-32 ~96
execute store success score #h74_7 oa.map2 run forceload query ~-32 ~112
execute store success score #h74_8 oa.map2 run forceload query ~-16 ~78
execute store success score #h74_9 oa.map2 run forceload query ~-16 ~80
execute store success score #h74_10 oa.map2 run forceload query ~-16 ~96
execute store success score #h74_11 oa.map2 run forceload query ~-16 ~112
forceload add ~-42 ~78 ~-3 ~117
forceload add ~-82 ~78 ~-43 ~117
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
