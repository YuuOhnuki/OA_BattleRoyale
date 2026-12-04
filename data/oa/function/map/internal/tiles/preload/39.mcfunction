execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~158 ~-82
execute store success score #had1 oa.map2 run forceload query ~158 ~-80
execute store success score #had2 oa.map2 run forceload query ~158 ~-64
execute store success score #had3 oa.map2 run forceload query ~158 ~-48
execute store success score #had4 oa.map2 run forceload query ~160 ~-82
execute store success score #had5 oa.map2 run forceload query ~160 ~-80
execute store success score #had6 oa.map2 run forceload query ~160 ~-64
execute store success score #had7 oa.map2 run forceload query ~160 ~-48
execute store success score #had8 oa.map2 run forceload query ~176 ~-82
execute store success score #had9 oa.map2 run forceload query ~176 ~-80
execute store success score #had10 oa.map2 run forceload query ~176 ~-64
execute store success score #had11 oa.map2 run forceload query ~176 ~-48
execute store success score #had12 oa.map2 run forceload query ~192 ~-82
execute store success score #had13 oa.map2 run forceload query ~192 ~-80
execute store success score #had14 oa.map2 run forceload query ~192 ~-64
execute store success score #had15 oa.map2 run forceload query ~192 ~-48
forceload add ~158 ~-82 ~202 ~-43
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
