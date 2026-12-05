execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h76_0 oa.map2 run forceload query ~38 ~78
execute store success score #h76_1 oa.map2 run forceload query ~38 ~80
execute store success score #h76_2 oa.map2 run forceload query ~38 ~96
execute store success score #h76_3 oa.map2 run forceload query ~38 ~112
execute store success score #h76_4 oa.map2 run forceload query ~48 ~78
execute store success score #h76_5 oa.map2 run forceload query ~48 ~80
execute store success score #h76_6 oa.map2 run forceload query ~48 ~96
execute store success score #h76_7 oa.map2 run forceload query ~48 ~112
execute store success score #h76_8 oa.map2 run forceload query ~64 ~78
execute store success score #h76_9 oa.map2 run forceload query ~64 ~80
execute store success score #h76_10 oa.map2 run forceload query ~64 ~96
execute store success score #h76_11 oa.map2 run forceload query ~64 ~112
forceload add ~38 ~78 ~77 ~117
forceload add ~-2 ~78 ~37 ~117
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
