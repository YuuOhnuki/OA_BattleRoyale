execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-162 ~118
execute store success score #had1 oa.map2 run forceload query ~-162 ~128
execute store success score #had2 oa.map2 run forceload query ~-162 ~144
execute store success score #had3 oa.map2 run forceload query ~-160 ~118
execute store success score #had4 oa.map2 run forceload query ~-160 ~128
execute store success score #had5 oa.map2 run forceload query ~-160 ~144
execute store success score #had6 oa.map2 run forceload query ~-144 ~118
execute store success score #had7 oa.map2 run forceload query ~-144 ~128
execute store success score #had8 oa.map2 run forceload query ~-144 ~144
execute store success score #had9 oa.map2 run forceload query ~-128 ~118
execute store success score #had10 oa.map2 run forceload query ~-128 ~128
execute store success score #had11 oa.map2 run forceload query ~-128 ~144
forceload add ~-162 ~118 ~-123 ~157
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
