execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~38 ~38
execute store success score #had1 oa.map2 run forceload query ~38 ~48
execute store success score #had2 oa.map2 run forceload query ~38 ~64
execute store success score #had3 oa.map2 run forceload query ~48 ~38
execute store success score #had4 oa.map2 run forceload query ~48 ~48
execute store success score #had5 oa.map2 run forceload query ~48 ~64
execute store success score #had6 oa.map2 run forceload query ~64 ~38
execute store success score #had7 oa.map2 run forceload query ~64 ~48
execute store success score #had8 oa.map2 run forceload query ~64 ~64
forceload add ~38 ~38 ~77 ~77
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
