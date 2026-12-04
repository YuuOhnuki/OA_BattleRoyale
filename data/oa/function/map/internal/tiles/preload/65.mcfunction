execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-2 ~38
execute store success score #had1 oa.map2 run forceload query ~-2 ~48
execute store success score #had2 oa.map2 run forceload query ~-2 ~64
execute store success score #had3 oa.map2 run forceload query ~0 ~38
execute store success score #had4 oa.map2 run forceload query ~0 ~48
execute store success score #had5 oa.map2 run forceload query ~0 ~64
execute store success score #had6 oa.map2 run forceload query ~16 ~38
execute store success score #had7 oa.map2 run forceload query ~16 ~48
execute store success score #had8 oa.map2 run forceload query ~16 ~64
execute store success score #had9 oa.map2 run forceload query ~32 ~38
execute store success score #had10 oa.map2 run forceload query ~32 ~48
execute store success score #had11 oa.map2 run forceload query ~32 ~64
forceload add ~-2 ~38 ~37 ~77
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
