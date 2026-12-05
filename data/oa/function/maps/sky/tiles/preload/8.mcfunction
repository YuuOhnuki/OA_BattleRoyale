execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h9_0 oa.map2 run forceload query ~158 ~-202
execute store success score #h9_1 oa.map2 run forceload query ~158 ~-192
execute store success score #h9_2 oa.map2 run forceload query ~158 ~-176
execute store success score #h9_3 oa.map2 run forceload query ~160 ~-202
execute store success score #h9_4 oa.map2 run forceload query ~160 ~-192
execute store success score #h9_5 oa.map2 run forceload query ~160 ~-176
execute store success score #h9_6 oa.map2 run forceload query ~176 ~-202
execute store success score #h9_7 oa.map2 run forceload query ~176 ~-192
execute store success score #h9_8 oa.map2 run forceload query ~176 ~-176
execute store success score #h9_9 oa.map2 run forceload query ~192 ~-202
execute store success score #h9_10 oa.map2 run forceload query ~192 ~-192
execute store success score #h9_11 oa.map2 run forceload query ~192 ~-176
forceload add ~158 ~-202 ~202 ~-163
forceload add ~118 ~-202 ~157 ~-163
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
