execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h72_0 oa.map2 run forceload query ~-122 ~78
execute store success score #h72_1 oa.map2 run forceload query ~-122 ~80
execute store success score #h72_2 oa.map2 run forceload query ~-122 ~96
execute store success score #h72_3 oa.map2 run forceload query ~-122 ~112
execute store success score #h72_4 oa.map2 run forceload query ~-112 ~78
execute store success score #h72_5 oa.map2 run forceload query ~-112 ~80
execute store success score #h72_6 oa.map2 run forceload query ~-112 ~96
execute store success score #h72_7 oa.map2 run forceload query ~-112 ~112
execute store success score #h72_8 oa.map2 run forceload query ~-96 ~78
execute store success score #h72_9 oa.map2 run forceload query ~-96 ~80
execute store success score #h72_10 oa.map2 run forceload query ~-96 ~96
execute store success score #h72_11 oa.map2 run forceload query ~-96 ~112
forceload add ~-122 ~78 ~-83 ~117
forceload add ~-162 ~78 ~-123 ~117
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
