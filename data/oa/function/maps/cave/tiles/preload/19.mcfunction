execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h20_0 oa.map2 run forceload query ~-202 ~-122
execute store success score #h20_1 oa.map2 run forceload query ~-202 ~-112
execute store success score #h20_2 oa.map2 run forceload query ~-202 ~-96
execute store success score #h20_3 oa.map2 run forceload query ~-192 ~-122
execute store success score #h20_4 oa.map2 run forceload query ~-192 ~-112
execute store success score #h20_5 oa.map2 run forceload query ~-192 ~-96
execute store success score #h20_6 oa.map2 run forceload query ~-176 ~-122
execute store success score #h20_7 oa.map2 run forceload query ~-176 ~-112
execute store success score #h20_8 oa.map2 run forceload query ~-176 ~-96
forceload add ~-202 ~-122 ~-163 ~-83
forceload add ~158 ~-162 ~202 ~-123
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
