execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h87_0 oa.map2 run forceload query ~78 ~118
execute store success score #h87_1 oa.map2 run forceload query ~78 ~128
execute store success score #h87_2 oa.map2 run forceload query ~78 ~144
execute store success score #h87_3 oa.map2 run forceload query ~80 ~118
execute store success score #h87_4 oa.map2 run forceload query ~80 ~128
execute store success score #h87_5 oa.map2 run forceload query ~80 ~144
execute store success score #h87_6 oa.map2 run forceload query ~96 ~118
execute store success score #h87_7 oa.map2 run forceload query ~96 ~128
execute store success score #h87_8 oa.map2 run forceload query ~96 ~144
execute store success score #h87_9 oa.map2 run forceload query ~112 ~118
execute store success score #h87_10 oa.map2 run forceload query ~112 ~128
execute store success score #h87_11 oa.map2 run forceload query ~112 ~144
forceload add ~78 ~118 ~117 ~157
forceload add ~38 ~118 ~77 ~157
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
