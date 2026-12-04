execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-202 ~118
execute store success score #had1 oa.map2 run forceload query ~-202 ~128
execute store success score #had2 oa.map2 run forceload query ~-202 ~144
execute store success score #had3 oa.map2 run forceload query ~-192 ~118
execute store success score #had4 oa.map2 run forceload query ~-192 ~128
execute store success score #had5 oa.map2 run forceload query ~-192 ~144
execute store success score #had6 oa.map2 run forceload query ~-176 ~118
execute store success score #had7 oa.map2 run forceload query ~-176 ~128
execute store success score #had8 oa.map2 run forceload query ~-176 ~144
forceload add ~-202 ~118 ~-163 ~157
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
