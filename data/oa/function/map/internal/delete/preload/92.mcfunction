scoreboard players set #delete_wait oa.map2 0
execute store success score #had0 oa.map2 run forceload query ~-122 ~158
execute store success score #had1 oa.map2 run forceload query ~-122 ~160
execute store success score #had2 oa.map2 run forceload query ~-122 ~176
execute store success score #had3 oa.map2 run forceload query ~-122 ~192
execute store success score #had4 oa.map2 run forceload query ~-112 ~158
execute store success score #had5 oa.map2 run forceload query ~-112 ~160
execute store success score #had6 oa.map2 run forceload query ~-112 ~176
execute store success score #had7 oa.map2 run forceload query ~-112 ~192
execute store success score #had8 oa.map2 run forceload query ~-96 ~158
execute store success score #had9 oa.map2 run forceload query ~-96 ~160
execute store success score #had10 oa.map2 run forceload query ~-96 ~176
execute store success score #had11 oa.map2 run forceload query ~-96 ~192
forceload add ~-122 ~158 ~-83 ~202
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/delete/wait 1t replace
