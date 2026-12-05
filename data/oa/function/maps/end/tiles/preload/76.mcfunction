execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h77_0 oa.map2 run forceload query ~78 ~78
execute store success score #h77_1 oa.map2 run forceload query ~78 ~80
execute store success score #h77_2 oa.map2 run forceload query ~78 ~96
execute store success score #h77_3 oa.map2 run forceload query ~78 ~112
execute store success score #h77_4 oa.map2 run forceload query ~80 ~78
execute store success score #h77_5 oa.map2 run forceload query ~80 ~80
execute store success score #h77_6 oa.map2 run forceload query ~80 ~96
execute store success score #h77_7 oa.map2 run forceload query ~80 ~112
execute store success score #h77_8 oa.map2 run forceload query ~96 ~78
execute store success score #h77_9 oa.map2 run forceload query ~96 ~80
execute store success score #h77_10 oa.map2 run forceload query ~96 ~96
execute store success score #h77_11 oa.map2 run forceload query ~96 ~112
execute store success score #h77_12 oa.map2 run forceload query ~112 ~78
execute store success score #h77_13 oa.map2 run forceload query ~112 ~80
execute store success score #h77_14 oa.map2 run forceload query ~112 ~96
execute store success score #h77_15 oa.map2 run forceload query ~112 ~112
forceload add ~78 ~78 ~117 ~117
forceload add ~38 ~78 ~77 ~117
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
