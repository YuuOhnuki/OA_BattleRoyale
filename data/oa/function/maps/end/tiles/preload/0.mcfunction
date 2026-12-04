execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-200 ~-200
execute store success score #had1 oa.map2 run forceload query ~-200 ~-192
execute store success score #had2 oa.map2 run forceload query ~-200 ~-176
execute store success score #had3 oa.map2 run forceload query ~-192 ~-200
execute store success score #had4 oa.map2 run forceload query ~-192 ~-192
execute store success score #had5 oa.map2 run forceload query ~-192 ~-176
execute store success score #had6 oa.map2 run forceload query ~-176 ~-200
execute store success score #had7 oa.map2 run forceload query ~-176 ~-192
execute store success score #had8 oa.map2 run forceload query ~-176 ~-176
forceload add ~-200 ~-200 ~-161 ~-161
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
