execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-42 ~-2
execute store success score #had1 oa.map2 run forceload query ~-42 ~0
execute store success score #had2 oa.map2 run forceload query ~-42 ~16
execute store success score #had3 oa.map2 run forceload query ~-42 ~32
execute store success score #had4 oa.map2 run forceload query ~-32 ~-2
execute store success score #had5 oa.map2 run forceload query ~-32 ~0
execute store success score #had6 oa.map2 run forceload query ~-32 ~16
execute store success score #had7 oa.map2 run forceload query ~-32 ~32
execute store success score #had8 oa.map2 run forceload query ~-16 ~-2
execute store success score #had9 oa.map2 run forceload query ~-16 ~0
execute store success score #had10 oa.map2 run forceload query ~-16 ~16
execute store success score #had11 oa.map2 run forceload query ~-16 ~32
forceload add ~-42 ~-2 ~-3 ~37
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
