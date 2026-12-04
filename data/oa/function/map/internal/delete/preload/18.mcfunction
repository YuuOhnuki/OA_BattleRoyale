scoreboard players set #delete_wait oa.map2 0
execute store success score #had0 oa.map2 run forceload query ~118 ~-162
execute store success score #had1 oa.map2 run forceload query ~118 ~-160
execute store success score #had2 oa.map2 run forceload query ~118 ~-144
execute store success score #had3 oa.map2 run forceload query ~118 ~-128
execute store success score #had4 oa.map2 run forceload query ~128 ~-162
execute store success score #had5 oa.map2 run forceload query ~128 ~-160
execute store success score #had6 oa.map2 run forceload query ~128 ~-144
execute store success score #had7 oa.map2 run forceload query ~128 ~-128
execute store success score #had8 oa.map2 run forceload query ~144 ~-162
execute store success score #had9 oa.map2 run forceload query ~144 ~-160
execute store success score #had10 oa.map2 run forceload query ~144 ~-144
execute store success score #had11 oa.map2 run forceload query ~144 ~-128
forceload add ~118 ~-162 ~157 ~-123
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/delete/wait 1t replace
