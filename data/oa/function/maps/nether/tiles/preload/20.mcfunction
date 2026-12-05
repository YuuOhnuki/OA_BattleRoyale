execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h21_0 oa.map2 run forceload query ~-162 ~-122
execute store success score #h21_1 oa.map2 run forceload query ~-162 ~-112
execute store success score #h21_2 oa.map2 run forceload query ~-162 ~-96
execute store success score #h21_3 oa.map2 run forceload query ~-160 ~-122
execute store success score #h21_4 oa.map2 run forceload query ~-160 ~-112
execute store success score #h21_5 oa.map2 run forceload query ~-160 ~-96
execute store success score #h21_6 oa.map2 run forceload query ~-144 ~-122
execute store success score #h21_7 oa.map2 run forceload query ~-144 ~-112
execute store success score #h21_8 oa.map2 run forceload query ~-144 ~-96
execute store success score #h21_9 oa.map2 run forceload query ~-128 ~-122
execute store success score #h21_10 oa.map2 run forceload query ~-128 ~-112
execute store success score #h21_11 oa.map2 run forceload query ~-128 ~-96
forceload add ~-162 ~-122 ~-123 ~-83
forceload add ~-202 ~-122 ~-163 ~-83
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
