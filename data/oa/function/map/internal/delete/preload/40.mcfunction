scoreboard players set #delete_wait oa.map2 0
execute store success score #had0 oa.map2 run forceload query ~-200 ~-40
execute store success score #had1 oa.map2 run forceload query ~-200 ~-32
execute store success score #had2 oa.map2 run forceload query ~-200 ~-16
execute store success score #had3 oa.map2 run forceload query ~-192 ~-40
execute store success score #had4 oa.map2 run forceload query ~-192 ~-32
execute store success score #had5 oa.map2 run forceload query ~-192 ~-16
execute store success score #had6 oa.map2 run forceload query ~-176 ~-40
execute store success score #had7 oa.map2 run forceload query ~-176 ~-32
execute store success score #had8 oa.map2 run forceload query ~-176 ~-16
forceload add ~-200 ~-40 ~-161 ~-1
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/delete/wait 1t replace
