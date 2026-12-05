execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h68_0 oa.map2 run forceload query ~118 ~38
execute store success score #h68_1 oa.map2 run forceload query ~118 ~48
execute store success score #h68_2 oa.map2 run forceload query ~118 ~64
execute store success score #h68_3 oa.map2 run forceload query ~128 ~38
execute store success score #h68_4 oa.map2 run forceload query ~128 ~48
execute store success score #h68_5 oa.map2 run forceload query ~128 ~64
execute store success score #h68_6 oa.map2 run forceload query ~144 ~38
execute store success score #h68_7 oa.map2 run forceload query ~144 ~48
execute store success score #h68_8 oa.map2 run forceload query ~144 ~64
forceload add ~118 ~38 ~157 ~77
forceload add ~78 ~38 ~117 ~77
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
