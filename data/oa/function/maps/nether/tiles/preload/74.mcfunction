execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-42 ~78
execute store success score #had1 oa.map2 run forceload query ~-42 ~80
execute store success score #had2 oa.map2 run forceload query ~-42 ~96
execute store success score #had3 oa.map2 run forceload query ~-42 ~112
execute store success score #had4 oa.map2 run forceload query ~-32 ~78
execute store success score #had5 oa.map2 run forceload query ~-32 ~80
execute store success score #had6 oa.map2 run forceload query ~-32 ~96
execute store success score #had7 oa.map2 run forceload query ~-32 ~112
execute store success score #had8 oa.map2 run forceload query ~-16 ~78
execute store success score #had9 oa.map2 run forceload query ~-16 ~80
execute store success score #had10 oa.map2 run forceload query ~-16 ~96
execute store success score #had11 oa.map2 run forceload query ~-16 ~112
forceload add ~-42 ~78 ~-3 ~117
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
