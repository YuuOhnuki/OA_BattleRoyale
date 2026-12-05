execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h97_0 oa.map2 run forceload query ~78 ~158
execute store success score #h97_1 oa.map2 run forceload query ~78 ~160
execute store success score #h97_2 oa.map2 run forceload query ~78 ~176
execute store success score #h97_3 oa.map2 run forceload query ~78 ~192
execute store success score #h97_4 oa.map2 run forceload query ~80 ~158
execute store success score #h97_5 oa.map2 run forceload query ~80 ~160
execute store success score #h97_6 oa.map2 run forceload query ~80 ~176
execute store success score #h97_7 oa.map2 run forceload query ~80 ~192
execute store success score #h97_8 oa.map2 run forceload query ~96 ~158
execute store success score #h97_9 oa.map2 run forceload query ~96 ~160
execute store success score #h97_10 oa.map2 run forceload query ~96 ~176
execute store success score #h97_11 oa.map2 run forceload query ~96 ~192
execute store success score #h97_12 oa.map2 run forceload query ~112 ~158
execute store success score #h97_13 oa.map2 run forceload query ~112 ~160
execute store success score #h97_14 oa.map2 run forceload query ~112 ~176
execute store success score #h97_15 oa.map2 run forceload query ~112 ~192
forceload add ~78 ~158 ~117 ~202
forceload add ~38 ~158 ~77 ~202
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
