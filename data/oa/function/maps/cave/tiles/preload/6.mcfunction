execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h7_0 oa.map2 run forceload query ~78 ~-202
execute store success score #h7_1 oa.map2 run forceload query ~78 ~-192
execute store success score #h7_2 oa.map2 run forceload query ~78 ~-176
execute store success score #h7_3 oa.map2 run forceload query ~80 ~-202
execute store success score #h7_4 oa.map2 run forceload query ~80 ~-192
execute store success score #h7_5 oa.map2 run forceload query ~80 ~-176
execute store success score #h7_6 oa.map2 run forceload query ~96 ~-202
execute store success score #h7_7 oa.map2 run forceload query ~96 ~-192
execute store success score #h7_8 oa.map2 run forceload query ~96 ~-176
execute store success score #h7_9 oa.map2 run forceload query ~112 ~-202
execute store success score #h7_10 oa.map2 run forceload query ~112 ~-192
execute store success score #h7_11 oa.map2 run forceload query ~112 ~-176
forceload add ~78 ~-202 ~117 ~-163
forceload add ~38 ~-202 ~77 ~-163
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
