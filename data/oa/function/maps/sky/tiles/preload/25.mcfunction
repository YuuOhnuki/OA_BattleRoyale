execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-2 ~-122
execute store success score #had1 oa.map2 run forceload query ~-2 ~-112
execute store success score #had2 oa.map2 run forceload query ~-2 ~-96
execute store success score #had3 oa.map2 run forceload query ~0 ~-122
execute store success score #had4 oa.map2 run forceload query ~0 ~-112
execute store success score #had5 oa.map2 run forceload query ~0 ~-96
execute store success score #had6 oa.map2 run forceload query ~16 ~-122
execute store success score #had7 oa.map2 run forceload query ~16 ~-112
execute store success score #had8 oa.map2 run forceload query ~16 ~-96
execute store success score #had9 oa.map2 run forceload query ~32 ~-122
execute store success score #had10 oa.map2 run forceload query ~32 ~-112
execute store success score #had11 oa.map2 run forceload query ~32 ~-96
forceload add ~-2 ~-122 ~37 ~-83
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
