execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-120 ~-40
execute store success score #had1 oa.map2 run forceload query ~-120 ~-32
execute store success score #had2 oa.map2 run forceload query ~-120 ~-16
execute store success score #had3 oa.map2 run forceload query ~-112 ~-40
execute store success score #had4 oa.map2 run forceload query ~-112 ~-32
execute store success score #had5 oa.map2 run forceload query ~-112 ~-16
execute store success score #had6 oa.map2 run forceload query ~-96 ~-40
execute store success score #had7 oa.map2 run forceload query ~-96 ~-32
execute store success score #had8 oa.map2 run forceload query ~-96 ~-16
forceload add ~-120 ~-40 ~-81 ~-1
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
