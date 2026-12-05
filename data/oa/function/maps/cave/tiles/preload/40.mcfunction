execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h41_0 oa.map2 run forceload query ~-162 ~-42
execute store success score #h41_1 oa.map2 run forceload query ~-162 ~-32
execute store success score #h41_2 oa.map2 run forceload query ~-162 ~-16
execute store success score #h41_3 oa.map2 run forceload query ~-160 ~-42
execute store success score #h41_4 oa.map2 run forceload query ~-160 ~-32
execute store success score #h41_5 oa.map2 run forceload query ~-160 ~-16
execute store success score #h41_6 oa.map2 run forceload query ~-144 ~-42
execute store success score #h41_7 oa.map2 run forceload query ~-144 ~-32
execute store success score #h41_8 oa.map2 run forceload query ~-144 ~-16
execute store success score #h41_9 oa.map2 run forceload query ~-128 ~-42
execute store success score #h41_10 oa.map2 run forceload query ~-128 ~-32
execute store success score #h41_11 oa.map2 run forceload query ~-128 ~-16
forceload add ~-162 ~-42 ~-123 ~-3
forceload add ~-202 ~-42 ~-163 ~-3
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
