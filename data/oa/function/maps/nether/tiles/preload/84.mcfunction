execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-42 ~118
execute store success score #had1 oa.map2 run forceload query ~-42 ~128
execute store success score #had2 oa.map2 run forceload query ~-42 ~144
execute store success score #had3 oa.map2 run forceload query ~-32 ~118
execute store success score #had4 oa.map2 run forceload query ~-32 ~128
execute store success score #had5 oa.map2 run forceload query ~-32 ~144
execute store success score #had6 oa.map2 run forceload query ~-16 ~118
execute store success score #had7 oa.map2 run forceload query ~-16 ~128
execute store success score #had8 oa.map2 run forceload query ~-16 ~144
forceload add ~-42 ~118 ~-3 ~157
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
