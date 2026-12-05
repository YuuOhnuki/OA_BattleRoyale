execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h69_0 oa.map2 run forceload query ~158 ~38
execute store success score #h69_1 oa.map2 run forceload query ~158 ~48
execute store success score #h69_2 oa.map2 run forceload query ~158 ~64
execute store success score #h69_3 oa.map2 run forceload query ~160 ~38
execute store success score #h69_4 oa.map2 run forceload query ~160 ~48
execute store success score #h69_5 oa.map2 run forceload query ~160 ~64
execute store success score #h69_6 oa.map2 run forceload query ~176 ~38
execute store success score #h69_7 oa.map2 run forceload query ~176 ~48
execute store success score #h69_8 oa.map2 run forceload query ~176 ~64
execute store success score #h69_9 oa.map2 run forceload query ~192 ~38
execute store success score #h69_10 oa.map2 run forceload query ~192 ~48
execute store success score #h69_11 oa.map2 run forceload query ~192 ~64
forceload add ~158 ~38 ~202 ~77
forceload add ~118 ~38 ~157 ~77
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
