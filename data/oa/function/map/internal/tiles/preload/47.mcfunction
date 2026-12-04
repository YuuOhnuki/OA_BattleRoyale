execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~78 ~-42
execute store success score #had1 oa.map2 run forceload query ~78 ~-32
execute store success score #had2 oa.map2 run forceload query ~78 ~-16
execute store success score #had3 oa.map2 run forceload query ~80 ~-42
execute store success score #had4 oa.map2 run forceload query ~80 ~-32
execute store success score #had5 oa.map2 run forceload query ~80 ~-16
execute store success score #had6 oa.map2 run forceload query ~96 ~-42
execute store success score #had7 oa.map2 run forceload query ~96 ~-32
execute store success score #had8 oa.map2 run forceload query ~96 ~-16
execute store success score #had9 oa.map2 run forceload query ~112 ~-42
execute store success score #had10 oa.map2 run forceload query ~112 ~-32
execute store success score #had11 oa.map2 run forceload query ~112 ~-16
forceload add ~78 ~-42 ~117 ~-3
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
