execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-122 ~-162
execute store success score #had1 oa.map2 run forceload query ~-122 ~-160
execute store success score #had2 oa.map2 run forceload query ~-122 ~-144
execute store success score #had3 oa.map2 run forceload query ~-122 ~-128
execute store success score #had4 oa.map2 run forceload query ~-112 ~-162
execute store success score #had5 oa.map2 run forceload query ~-112 ~-160
execute store success score #had6 oa.map2 run forceload query ~-112 ~-144
execute store success score #had7 oa.map2 run forceload query ~-112 ~-128
execute store success score #had8 oa.map2 run forceload query ~-96 ~-162
execute store success score #had9 oa.map2 run forceload query ~-96 ~-160
execute store success score #had10 oa.map2 run forceload query ~-96 ~-144
execute store success score #had11 oa.map2 run forceload query ~-96 ~-128
forceload add ~-122 ~-162 ~-83 ~-123
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
