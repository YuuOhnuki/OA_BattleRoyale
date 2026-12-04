scoreboard players set #delete_wait oa.map2 0
execute store success score #had0 oa.map2 run forceload query ~38 ~-202
execute store success score #had1 oa.map2 run forceload query ~38 ~-192
execute store success score #had2 oa.map2 run forceload query ~38 ~-176
execute store success score #had3 oa.map2 run forceload query ~48 ~-202
execute store success score #had4 oa.map2 run forceload query ~48 ~-192
execute store success score #had5 oa.map2 run forceload query ~48 ~-176
execute store success score #had6 oa.map2 run forceload query ~64 ~-202
execute store success score #had7 oa.map2 run forceload query ~64 ~-192
execute store success score #had8 oa.map2 run forceload query ~64 ~-176
forceload add ~38 ~-202 ~77 ~-163
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/delete/wait 1t replace
