execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-42 ~158
execute store success score #had1 oa.map2 run forceload query ~-42 ~160
execute store success score #had2 oa.map2 run forceload query ~-42 ~176
execute store success score #had3 oa.map2 run forceload query ~-42 ~192
execute store success score #had4 oa.map2 run forceload query ~-32 ~158
execute store success score #had5 oa.map2 run forceload query ~-32 ~160
execute store success score #had6 oa.map2 run forceload query ~-32 ~176
execute store success score #had7 oa.map2 run forceload query ~-32 ~192
execute store success score #had8 oa.map2 run forceload query ~-16 ~158
execute store success score #had9 oa.map2 run forceload query ~-16 ~160
execute store success score #had10 oa.map2 run forceload query ~-16 ~176
execute store success score #had11 oa.map2 run forceload query ~-16 ~192
forceload add ~-42 ~158 ~-3 ~202
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
