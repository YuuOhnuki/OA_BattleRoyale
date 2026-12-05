execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h60_0 oa.map2 run forceload query ~-202 ~38
execute store success score #h60_1 oa.map2 run forceload query ~-202 ~48
execute store success score #h60_2 oa.map2 run forceload query ~-202 ~64
execute store success score #h60_3 oa.map2 run forceload query ~-192 ~38
execute store success score #h60_4 oa.map2 run forceload query ~-192 ~48
execute store success score #h60_5 oa.map2 run forceload query ~-192 ~64
execute store success score #h60_6 oa.map2 run forceload query ~-176 ~38
execute store success score #h60_7 oa.map2 run forceload query ~-176 ~48
execute store success score #h60_8 oa.map2 run forceload query ~-176 ~64
forceload add ~-202 ~38 ~-163 ~77
forceload add ~158 ~-2 ~202 ~37
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
