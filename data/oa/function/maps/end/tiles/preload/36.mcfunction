execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h37_0 oa.map2 run forceload query ~78 ~-82
execute store success score #h37_1 oa.map2 run forceload query ~78 ~-80
execute store success score #h37_2 oa.map2 run forceload query ~78 ~-64
execute store success score #h37_3 oa.map2 run forceload query ~78 ~-48
execute store success score #h37_4 oa.map2 run forceload query ~80 ~-82
execute store success score #h37_5 oa.map2 run forceload query ~80 ~-80
execute store success score #h37_6 oa.map2 run forceload query ~80 ~-64
execute store success score #h37_7 oa.map2 run forceload query ~80 ~-48
execute store success score #h37_8 oa.map2 run forceload query ~96 ~-82
execute store success score #h37_9 oa.map2 run forceload query ~96 ~-80
execute store success score #h37_10 oa.map2 run forceload query ~96 ~-64
execute store success score #h37_11 oa.map2 run forceload query ~96 ~-48
execute store success score #h37_12 oa.map2 run forceload query ~112 ~-82
execute store success score #h37_13 oa.map2 run forceload query ~112 ~-80
execute store success score #h37_14 oa.map2 run forceload query ~112 ~-64
execute store success score #h37_15 oa.map2 run forceload query ~112 ~-48
forceload add ~78 ~-82 ~117 ~-43
forceload add ~38 ~-82 ~77 ~-43
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
