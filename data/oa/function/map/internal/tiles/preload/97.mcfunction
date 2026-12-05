execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h98_0 oa.map2 run forceload query ~118 ~158
execute store success score #h98_1 oa.map2 run forceload query ~118 ~160
execute store success score #h98_2 oa.map2 run forceload query ~118 ~176
execute store success score #h98_3 oa.map2 run forceload query ~118 ~192
execute store success score #h98_4 oa.map2 run forceload query ~128 ~158
execute store success score #h98_5 oa.map2 run forceload query ~128 ~160
execute store success score #h98_6 oa.map2 run forceload query ~128 ~176
execute store success score #h98_7 oa.map2 run forceload query ~128 ~192
execute store success score #h98_8 oa.map2 run forceload query ~144 ~158
execute store success score #h98_9 oa.map2 run forceload query ~144 ~160
execute store success score #h98_10 oa.map2 run forceload query ~144 ~176
execute store success score #h98_11 oa.map2 run forceload query ~144 ~192
forceload add ~118 ~158 ~157 ~202
forceload add ~78 ~158 ~117 ~202
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
