scoreboard players set #delete_wait oa.map2 0
execute store success score #had0 oa.map2 run forceload query ~-42 ~38
execute store success score #had1 oa.map2 run forceload query ~-42 ~48
execute store success score #had2 oa.map2 run forceload query ~-42 ~64
execute store success score #had3 oa.map2 run forceload query ~-32 ~38
execute store success score #had4 oa.map2 run forceload query ~-32 ~48
execute store success score #had5 oa.map2 run forceload query ~-32 ~64
execute store success score #had6 oa.map2 run forceload query ~-16 ~38
execute store success score #had7 oa.map2 run forceload query ~-16 ~48
execute store success score #had8 oa.map2 run forceload query ~-16 ~64
forceload add ~-42 ~38 ~-3 ~77
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/delete/wait 1t replace
