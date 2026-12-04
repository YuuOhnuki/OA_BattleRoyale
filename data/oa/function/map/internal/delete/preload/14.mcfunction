scoreboard players set #delete_wait oa.map2 0
execute store success score #had0 oa.map2 run forceload query ~-40 ~-160
execute store success score #had1 oa.map2 run forceload query ~-40 ~-144
execute store success score #had2 oa.map2 run forceload query ~-40 ~-128
execute store success score #had3 oa.map2 run forceload query ~-32 ~-160
execute store success score #had4 oa.map2 run forceload query ~-32 ~-144
execute store success score #had5 oa.map2 run forceload query ~-32 ~-128
execute store success score #had6 oa.map2 run forceload query ~-16 ~-160
execute store success score #had7 oa.map2 run forceload query ~-16 ~-144
execute store success score #had8 oa.map2 run forceload query ~-16 ~-128
forceload add ~-40 ~-160 ~-1 ~-121
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/delete/wait 1t replace
