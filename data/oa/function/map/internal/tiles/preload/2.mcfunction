execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-122 ~-202
execute store success score #had1 oa.map2 run forceload query ~-122 ~-192
execute store success score #had2 oa.map2 run forceload query ~-122 ~-176
execute store success score #had3 oa.map2 run forceload query ~-112 ~-202
execute store success score #had4 oa.map2 run forceload query ~-112 ~-192
execute store success score #had5 oa.map2 run forceload query ~-112 ~-176
execute store success score #had6 oa.map2 run forceload query ~-96 ~-202
execute store success score #had7 oa.map2 run forceload query ~-96 ~-192
execute store success score #had8 oa.map2 run forceload query ~-96 ~-176
forceload add ~-122 ~-202 ~-83 ~-163
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
