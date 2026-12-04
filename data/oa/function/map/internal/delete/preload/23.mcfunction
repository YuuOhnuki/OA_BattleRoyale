scoreboard players set #delete_wait oa.map2 0
execute store success score #had0 oa.map2 run forceload query ~-82 ~-122
execute store success score #had1 oa.map2 run forceload query ~-82 ~-112
execute store success score #had2 oa.map2 run forceload query ~-82 ~-96
execute store success score #had3 oa.map2 run forceload query ~-80 ~-122
execute store success score #had4 oa.map2 run forceload query ~-80 ~-112
execute store success score #had5 oa.map2 run forceload query ~-80 ~-96
execute store success score #had6 oa.map2 run forceload query ~-64 ~-122
execute store success score #had7 oa.map2 run forceload query ~-64 ~-112
execute store success score #had8 oa.map2 run forceload query ~-64 ~-96
execute store success score #had9 oa.map2 run forceload query ~-48 ~-122
execute store success score #had10 oa.map2 run forceload query ~-48 ~-112
execute store success score #had11 oa.map2 run forceload query ~-48 ~-96
forceload add ~-82 ~-122 ~-43 ~-83
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/delete/wait 1t replace
