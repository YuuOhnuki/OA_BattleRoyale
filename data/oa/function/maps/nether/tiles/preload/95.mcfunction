execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h96_0 oa.map2 run forceload query ~38 ~158
execute store success score #h96_1 oa.map2 run forceload query ~38 ~160
execute store success score #h96_2 oa.map2 run forceload query ~38 ~176
execute store success score #h96_3 oa.map2 run forceload query ~38 ~192
execute store success score #h96_4 oa.map2 run forceload query ~48 ~158
execute store success score #h96_5 oa.map2 run forceload query ~48 ~160
execute store success score #h96_6 oa.map2 run forceload query ~48 ~176
execute store success score #h96_7 oa.map2 run forceload query ~48 ~192
execute store success score #h96_8 oa.map2 run forceload query ~64 ~158
execute store success score #h96_9 oa.map2 run forceload query ~64 ~160
execute store success score #h96_10 oa.map2 run forceload query ~64 ~176
execute store success score #h96_11 oa.map2 run forceload query ~64 ~192
forceload add ~38 ~158 ~77 ~202
forceload add ~-2 ~158 ~37 ~202
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
