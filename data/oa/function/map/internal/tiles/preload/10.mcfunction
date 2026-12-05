execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h11_0 oa.map2 run forceload query ~-162 ~-162
execute store success score #h11_1 oa.map2 run forceload query ~-162 ~-160
execute store success score #h11_2 oa.map2 run forceload query ~-162 ~-144
execute store success score #h11_3 oa.map2 run forceload query ~-162 ~-128
execute store success score #h11_4 oa.map2 run forceload query ~-160 ~-162
execute store success score #h11_5 oa.map2 run forceload query ~-160 ~-160
execute store success score #h11_6 oa.map2 run forceload query ~-160 ~-144
execute store success score #h11_7 oa.map2 run forceload query ~-160 ~-128
execute store success score #h11_8 oa.map2 run forceload query ~-144 ~-162
execute store success score #h11_9 oa.map2 run forceload query ~-144 ~-160
execute store success score #h11_10 oa.map2 run forceload query ~-144 ~-144
execute store success score #h11_11 oa.map2 run forceload query ~-144 ~-128
execute store success score #h11_12 oa.map2 run forceload query ~-128 ~-162
execute store success score #h11_13 oa.map2 run forceload query ~-128 ~-160
execute store success score #h11_14 oa.map2 run forceload query ~-128 ~-144
execute store success score #h11_15 oa.map2 run forceload query ~-128 ~-128
forceload add ~-162 ~-162 ~-123 ~-123
forceload add ~-202 ~-162 ~-163 ~-123
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
