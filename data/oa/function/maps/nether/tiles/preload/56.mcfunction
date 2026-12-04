execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~38 ~-2
execute store success score #had1 oa.map2 run forceload query ~38 ~0
execute store success score #had2 oa.map2 run forceload query ~38 ~16
execute store success score #had3 oa.map2 run forceload query ~38 ~32
execute store success score #had4 oa.map2 run forceload query ~48 ~-2
execute store success score #had5 oa.map2 run forceload query ~48 ~0
execute store success score #had6 oa.map2 run forceload query ~48 ~16
execute store success score #had7 oa.map2 run forceload query ~48 ~32
execute store success score #had8 oa.map2 run forceload query ~64 ~-2
execute store success score #had9 oa.map2 run forceload query ~64 ~0
execute store success score #had10 oa.map2 run forceload query ~64 ~16
execute store success score #had11 oa.map2 run forceload query ~64 ~32
forceload add ~38 ~-2 ~77 ~37
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
