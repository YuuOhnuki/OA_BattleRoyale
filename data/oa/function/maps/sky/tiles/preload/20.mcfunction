execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-200 ~-120
execute store success score #had1 oa.map2 run forceload query ~-200 ~-112
execute store success score #had2 oa.map2 run forceload query ~-200 ~-96
execute store success score #had3 oa.map2 run forceload query ~-192 ~-120
execute store success score #had4 oa.map2 run forceload query ~-192 ~-112
execute store success score #had5 oa.map2 run forceload query ~-192 ~-96
execute store success score #had6 oa.map2 run forceload query ~-176 ~-120
execute store success score #had7 oa.map2 run forceload query ~-176 ~-112
execute store success score #had8 oa.map2 run forceload query ~-176 ~-96
forceload add ~-200 ~-120 ~-161 ~-81
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
