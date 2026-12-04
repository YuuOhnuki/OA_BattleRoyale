execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-80 ~-200
execute store success score #had1 oa.map2 run forceload query ~-80 ~-192
execute store success score #had2 oa.map2 run forceload query ~-80 ~-176
execute store success score #had3 oa.map2 run forceload query ~-64 ~-200
execute store success score #had4 oa.map2 run forceload query ~-64 ~-192
execute store success score #had5 oa.map2 run forceload query ~-64 ~-176
execute store success score #had6 oa.map2 run forceload query ~-48 ~-200
execute store success score #had7 oa.map2 run forceload query ~-48 ~-192
execute store success score #had8 oa.map2 run forceload query ~-48 ~-176
forceload add ~-80 ~-200 ~-41 ~-161
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
