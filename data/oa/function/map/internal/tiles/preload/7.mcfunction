execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h8_0 oa.map2 run forceload query ~118 ~-202
execute store success score #h8_1 oa.map2 run forceload query ~118 ~-192
execute store success score #h8_2 oa.map2 run forceload query ~118 ~-176
execute store success score #h8_3 oa.map2 run forceload query ~128 ~-202
execute store success score #h8_4 oa.map2 run forceload query ~128 ~-192
execute store success score #h8_5 oa.map2 run forceload query ~128 ~-176
execute store success score #h8_6 oa.map2 run forceload query ~144 ~-202
execute store success score #h8_7 oa.map2 run forceload query ~144 ~-192
execute store success score #h8_8 oa.map2 run forceload query ~144 ~-176
forceload add ~118 ~-202 ~157 ~-163
forceload add ~78 ~-202 ~117 ~-163
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
