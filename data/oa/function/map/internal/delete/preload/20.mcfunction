scoreboard players set #delete_wait oa.map2 0
execute store success score #had0 oa.map2 run forceload query ~-202 ~-122
execute store success score #had1 oa.map2 run forceload query ~-202 ~-112
execute store success score #had2 oa.map2 run forceload query ~-202 ~-96
execute store success score #had3 oa.map2 run forceload query ~-192 ~-122
execute store success score #had4 oa.map2 run forceload query ~-192 ~-112
execute store success score #had5 oa.map2 run forceload query ~-192 ~-96
execute store success score #had6 oa.map2 run forceload query ~-176 ~-122
execute store success score #had7 oa.map2 run forceload query ~-176 ~-112
execute store success score #had8 oa.map2 run forceload query ~-176 ~-96
forceload add ~-202 ~-122 ~-163 ~-83
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/delete/wait 1t replace
