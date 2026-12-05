execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h90_0 oa.map2 run forceload query ~-202 ~158
execute store success score #h90_1 oa.map2 run forceload query ~-202 ~160
execute store success score #h90_2 oa.map2 run forceload query ~-202 ~176
execute store success score #h90_3 oa.map2 run forceload query ~-202 ~192
execute store success score #h90_4 oa.map2 run forceload query ~-192 ~158
execute store success score #h90_5 oa.map2 run forceload query ~-192 ~160
execute store success score #h90_6 oa.map2 run forceload query ~-192 ~176
execute store success score #h90_7 oa.map2 run forceload query ~-192 ~192
execute store success score #h90_8 oa.map2 run forceload query ~-176 ~158
execute store success score #h90_9 oa.map2 run forceload query ~-176 ~160
execute store success score #h90_10 oa.map2 run forceload query ~-176 ~176
execute store success score #h90_11 oa.map2 run forceload query ~-176 ~192
forceload add ~-202 ~158 ~-163 ~202
forceload add ~158 ~118 ~202 ~157
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
