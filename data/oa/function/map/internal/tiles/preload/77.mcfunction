execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h78_0 oa.map2 run forceload query ~118 ~78
execute store success score #h78_1 oa.map2 run forceload query ~118 ~80
execute store success score #h78_2 oa.map2 run forceload query ~118 ~96
execute store success score #h78_3 oa.map2 run forceload query ~118 ~112
execute store success score #h78_4 oa.map2 run forceload query ~128 ~78
execute store success score #h78_5 oa.map2 run forceload query ~128 ~80
execute store success score #h78_6 oa.map2 run forceload query ~128 ~96
execute store success score #h78_7 oa.map2 run forceload query ~128 ~112
execute store success score #h78_8 oa.map2 run forceload query ~144 ~78
execute store success score #h78_9 oa.map2 run forceload query ~144 ~80
execute store success score #h78_10 oa.map2 run forceload query ~144 ~96
execute store success score #h78_11 oa.map2 run forceload query ~144 ~112
forceload add ~118 ~78 ~157 ~117
forceload add ~78 ~78 ~117 ~117
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
