execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h10_0 oa.map2 run forceload query ~-202 ~-162
execute store success score #h10_1 oa.map2 run forceload query ~-202 ~-160
execute store success score #h10_2 oa.map2 run forceload query ~-202 ~-144
execute store success score #h10_3 oa.map2 run forceload query ~-202 ~-128
execute store success score #h10_4 oa.map2 run forceload query ~-192 ~-162
execute store success score #h10_5 oa.map2 run forceload query ~-192 ~-160
execute store success score #h10_6 oa.map2 run forceload query ~-192 ~-144
execute store success score #h10_7 oa.map2 run forceload query ~-192 ~-128
execute store success score #h10_8 oa.map2 run forceload query ~-176 ~-162
execute store success score #h10_9 oa.map2 run forceload query ~-176 ~-160
execute store success score #h10_10 oa.map2 run forceload query ~-176 ~-144
execute store success score #h10_11 oa.map2 run forceload query ~-176 ~-128
forceload add ~-202 ~-162 ~-163 ~-123
forceload add ~158 ~-202 ~202 ~-163
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
