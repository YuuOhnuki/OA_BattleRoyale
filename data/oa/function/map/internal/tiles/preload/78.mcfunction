execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h79_0 oa.map2 run forceload query ~158 ~78
execute store success score #h79_1 oa.map2 run forceload query ~158 ~80
execute store success score #h79_2 oa.map2 run forceload query ~158 ~96
execute store success score #h79_3 oa.map2 run forceload query ~158 ~112
execute store success score #h79_4 oa.map2 run forceload query ~160 ~78
execute store success score #h79_5 oa.map2 run forceload query ~160 ~80
execute store success score #h79_6 oa.map2 run forceload query ~160 ~96
execute store success score #h79_7 oa.map2 run forceload query ~160 ~112
execute store success score #h79_8 oa.map2 run forceload query ~176 ~78
execute store success score #h79_9 oa.map2 run forceload query ~176 ~80
execute store success score #h79_10 oa.map2 run forceload query ~176 ~96
execute store success score #h79_11 oa.map2 run forceload query ~176 ~112
execute store success score #h79_12 oa.map2 run forceload query ~192 ~78
execute store success score #h79_13 oa.map2 run forceload query ~192 ~80
execute store success score #h79_14 oa.map2 run forceload query ~192 ~96
execute store success score #h79_15 oa.map2 run forceload query ~192 ~112
forceload add ~158 ~78 ~202 ~117
forceload add ~118 ~78 ~157 ~117
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
