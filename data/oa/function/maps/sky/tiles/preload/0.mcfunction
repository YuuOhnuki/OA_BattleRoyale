execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h0_0 oa.map2 run forceload query ~-202 ~-202
execute store success score #h0_1 oa.map2 run forceload query ~-202 ~-192
execute store success score #h0_2 oa.map2 run forceload query ~-202 ~-176
execute store success score #h0_3 oa.map2 run forceload query ~-192 ~-202
execute store success score #h0_4 oa.map2 run forceload query ~-192 ~-192
execute store success score #h0_5 oa.map2 run forceload query ~-192 ~-176
execute store success score #h0_6 oa.map2 run forceload query ~-176 ~-202
execute store success score #h0_7 oa.map2 run forceload query ~-176 ~-192
execute store success score #h0_8 oa.map2 run forceload query ~-176 ~-176
forceload add ~-202 ~-202 ~-163 ~-163
execute store success score #h1_0 oa.map2 run forceload query ~-162 ~-202
execute store success score #h1_1 oa.map2 run forceload query ~-162 ~-192
execute store success score #h1_2 oa.map2 run forceload query ~-162 ~-176
execute store success score #h1_3 oa.map2 run forceload query ~-160 ~-202
execute store success score #h1_4 oa.map2 run forceload query ~-160 ~-192
execute store success score #h1_5 oa.map2 run forceload query ~-160 ~-176
execute store success score #h1_6 oa.map2 run forceload query ~-144 ~-202
execute store success score #h1_7 oa.map2 run forceload query ~-144 ~-192
execute store success score #h1_8 oa.map2 run forceload query ~-144 ~-176
execute store success score #h1_9 oa.map2 run forceload query ~-128 ~-202
execute store success score #h1_10 oa.map2 run forceload query ~-128 ~-192
execute store success score #h1_11 oa.map2 run forceload query ~-128 ~-176
forceload add ~-162 ~-202 ~-123 ~-163
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
