execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~118 ~-42
execute store success score #had1 oa.map2 run forceload query ~118 ~-32
execute store success score #had2 oa.map2 run forceload query ~118 ~-16
execute store success score #had3 oa.map2 run forceload query ~128 ~-42
execute store success score #had4 oa.map2 run forceload query ~128 ~-32
execute store success score #had5 oa.map2 run forceload query ~128 ~-16
execute store success score #had6 oa.map2 run forceload query ~144 ~-42
execute store success score #had7 oa.map2 run forceload query ~144 ~-32
execute store success score #had8 oa.map2 run forceload query ~144 ~-16
forceload add ~118 ~-42 ~157 ~-3
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
