execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-122 ~-2
execute store success score #had1 oa.map2 run forceload query ~-122 ~0
execute store success score #had2 oa.map2 run forceload query ~-122 ~16
execute store success score #had3 oa.map2 run forceload query ~-122 ~32
execute store success score #had4 oa.map2 run forceload query ~-112 ~-2
execute store success score #had5 oa.map2 run forceload query ~-112 ~0
execute store success score #had6 oa.map2 run forceload query ~-112 ~16
execute store success score #had7 oa.map2 run forceload query ~-112 ~32
execute store success score #had8 oa.map2 run forceload query ~-96 ~-2
execute store success score #had9 oa.map2 run forceload query ~-96 ~0
execute store success score #had10 oa.map2 run forceload query ~-96 ~16
execute store success score #had11 oa.map2 run forceload query ~-96 ~32
forceload add ~-122 ~-2 ~-83 ~37
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
