execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h40_0 oa.map2 run forceload query ~-202 ~-42
execute store success score #h40_1 oa.map2 run forceload query ~-202 ~-32
execute store success score #h40_2 oa.map2 run forceload query ~-202 ~-16
execute store success score #h40_3 oa.map2 run forceload query ~-192 ~-42
execute store success score #h40_4 oa.map2 run forceload query ~-192 ~-32
execute store success score #h40_5 oa.map2 run forceload query ~-192 ~-16
execute store success score #h40_6 oa.map2 run forceload query ~-176 ~-42
execute store success score #h40_7 oa.map2 run forceload query ~-176 ~-32
execute store success score #h40_8 oa.map2 run forceload query ~-176 ~-16
forceload add ~-202 ~-42 ~-163 ~-3
forceload add ~158 ~-82 ~202 ~-43
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
