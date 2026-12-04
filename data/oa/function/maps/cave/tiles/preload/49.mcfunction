execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~158 ~-42
execute store success score #had1 oa.map2 run forceload query ~158 ~-32
execute store success score #had2 oa.map2 run forceload query ~158 ~-16
execute store success score #had3 oa.map2 run forceload query ~160 ~-42
execute store success score #had4 oa.map2 run forceload query ~160 ~-32
execute store success score #had5 oa.map2 run forceload query ~160 ~-16
execute store success score #had6 oa.map2 run forceload query ~176 ~-42
execute store success score #had7 oa.map2 run forceload query ~176 ~-32
execute store success score #had8 oa.map2 run forceload query ~176 ~-16
execute store success score #had9 oa.map2 run forceload query ~192 ~-42
execute store success score #had10 oa.map2 run forceload query ~192 ~-32
execute store success score #had11 oa.map2 run forceload query ~192 ~-16
forceload add ~158 ~-42 ~202 ~-3
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
