execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h86_0 oa.map2 run forceload query ~38 ~118
execute store success score #h86_1 oa.map2 run forceload query ~38 ~128
execute store success score #h86_2 oa.map2 run forceload query ~38 ~144
execute store success score #h86_3 oa.map2 run forceload query ~48 ~118
execute store success score #h86_4 oa.map2 run forceload query ~48 ~128
execute store success score #h86_5 oa.map2 run forceload query ~48 ~144
execute store success score #h86_6 oa.map2 run forceload query ~64 ~118
execute store success score #h86_7 oa.map2 run forceload query ~64 ~128
execute store success score #h86_8 oa.map2 run forceload query ~64 ~144
forceload add ~38 ~118 ~77 ~157
forceload add ~-2 ~118 ~37 ~157
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
