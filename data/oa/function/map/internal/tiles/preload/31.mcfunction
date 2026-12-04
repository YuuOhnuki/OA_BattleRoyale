execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-162 ~-82
execute store success score #had1 oa.map2 run forceload query ~-162 ~-80
execute store success score #had2 oa.map2 run forceload query ~-162 ~-64
execute store success score #had3 oa.map2 run forceload query ~-162 ~-48
execute store success score #had4 oa.map2 run forceload query ~-160 ~-82
execute store success score #had5 oa.map2 run forceload query ~-160 ~-80
execute store success score #had6 oa.map2 run forceload query ~-160 ~-64
execute store success score #had7 oa.map2 run forceload query ~-160 ~-48
execute store success score #had8 oa.map2 run forceload query ~-144 ~-82
execute store success score #had9 oa.map2 run forceload query ~-144 ~-80
execute store success score #had10 oa.map2 run forceload query ~-144 ~-64
execute store success score #had11 oa.map2 run forceload query ~-144 ~-48
execute store success score #had12 oa.map2 run forceload query ~-128 ~-82
execute store success score #had13 oa.map2 run forceload query ~-128 ~-80
execute store success score #had14 oa.map2 run forceload query ~-128 ~-64
execute store success score #had15 oa.map2 run forceload query ~-128 ~-48
forceload add ~-162 ~-82 ~-123 ~-43
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
