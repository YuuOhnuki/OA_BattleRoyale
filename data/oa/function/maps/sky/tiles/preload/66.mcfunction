execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h67_0 oa.map2 run forceload query ~78 ~38
execute store success score #h67_1 oa.map2 run forceload query ~78 ~48
execute store success score #h67_2 oa.map2 run forceload query ~78 ~64
execute store success score #h67_3 oa.map2 run forceload query ~80 ~38
execute store success score #h67_4 oa.map2 run forceload query ~80 ~48
execute store success score #h67_5 oa.map2 run forceload query ~80 ~64
execute store success score #h67_6 oa.map2 run forceload query ~96 ~38
execute store success score #h67_7 oa.map2 run forceload query ~96 ~48
execute store success score #h67_8 oa.map2 run forceload query ~96 ~64
execute store success score #h67_9 oa.map2 run forceload query ~112 ~38
execute store success score #h67_10 oa.map2 run forceload query ~112 ~48
execute store success score #h67_11 oa.map2 run forceload query ~112 ~64
forceload add ~78 ~38 ~117 ~77
forceload add ~38 ~38 ~77 ~77
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
