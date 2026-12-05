execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h12_0 oa.map2 run forceload query ~-122 ~-162
execute store success score #h12_1 oa.map2 run forceload query ~-122 ~-160
execute store success score #h12_2 oa.map2 run forceload query ~-122 ~-144
execute store success score #h12_3 oa.map2 run forceload query ~-122 ~-128
execute store success score #h12_4 oa.map2 run forceload query ~-112 ~-162
execute store success score #h12_5 oa.map2 run forceload query ~-112 ~-160
execute store success score #h12_6 oa.map2 run forceload query ~-112 ~-144
execute store success score #h12_7 oa.map2 run forceload query ~-112 ~-128
execute store success score #h12_8 oa.map2 run forceload query ~-96 ~-162
execute store success score #h12_9 oa.map2 run forceload query ~-96 ~-160
execute store success score #h12_10 oa.map2 run forceload query ~-96 ~-144
execute store success score #h12_11 oa.map2 run forceload query ~-96 ~-128
forceload add ~-122 ~-162 ~-83 ~-123
forceload add ~-162 ~-162 ~-123 ~-123
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
