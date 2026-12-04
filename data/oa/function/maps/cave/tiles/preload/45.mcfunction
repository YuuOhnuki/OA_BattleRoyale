execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-2 ~-42
execute store success score #had1 oa.map2 run forceload query ~-2 ~-32
execute store success score #had2 oa.map2 run forceload query ~-2 ~-16
execute store success score #had3 oa.map2 run forceload query ~0 ~-42
execute store success score #had4 oa.map2 run forceload query ~0 ~-32
execute store success score #had5 oa.map2 run forceload query ~0 ~-16
execute store success score #had6 oa.map2 run forceload query ~16 ~-42
execute store success score #had7 oa.map2 run forceload query ~16 ~-32
execute store success score #had8 oa.map2 run forceload query ~16 ~-16
execute store success score #had9 oa.map2 run forceload query ~32 ~-42
execute store success score #had10 oa.map2 run forceload query ~32 ~-32
execute store success score #had11 oa.map2 run forceload query ~32 ~-16
forceload add ~-2 ~-42 ~37 ~-3
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
