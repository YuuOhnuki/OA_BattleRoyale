execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-122 ~-82
execute store success score #had1 oa.map2 run forceload query ~-122 ~-80
execute store success score #had2 oa.map2 run forceload query ~-122 ~-64
execute store success score #had3 oa.map2 run forceload query ~-122 ~-48
execute store success score #had4 oa.map2 run forceload query ~-112 ~-82
execute store success score #had5 oa.map2 run forceload query ~-112 ~-80
execute store success score #had6 oa.map2 run forceload query ~-112 ~-64
execute store success score #had7 oa.map2 run forceload query ~-112 ~-48
execute store success score #had8 oa.map2 run forceload query ~-96 ~-82
execute store success score #had9 oa.map2 run forceload query ~-96 ~-80
execute store success score #had10 oa.map2 run forceload query ~-96 ~-64
execute store success score #had11 oa.map2 run forceload query ~-96 ~-48
forceload add ~-122 ~-82 ~-83 ~-43
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
