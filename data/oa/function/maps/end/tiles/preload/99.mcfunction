execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~158 ~158
execute store success score #had1 oa.map2 run forceload query ~158 ~160
execute store success score #had2 oa.map2 run forceload query ~158 ~176
execute store success score #had3 oa.map2 run forceload query ~158 ~192
execute store success score #had4 oa.map2 run forceload query ~160 ~158
execute store success score #had5 oa.map2 run forceload query ~160 ~160
execute store success score #had6 oa.map2 run forceload query ~160 ~176
execute store success score #had7 oa.map2 run forceload query ~160 ~192
execute store success score #had8 oa.map2 run forceload query ~176 ~158
execute store success score #had9 oa.map2 run forceload query ~176 ~160
execute store success score #had10 oa.map2 run forceload query ~176 ~176
execute store success score #had11 oa.map2 run forceload query ~176 ~192
execute store success score #had12 oa.map2 run forceload query ~192 ~158
execute store success score #had13 oa.map2 run forceload query ~192 ~160
execute store success score #had14 oa.map2 run forceload query ~192 ~176
execute store success score #had15 oa.map2 run forceload query ~192 ~192
forceload add ~158 ~158 ~202 ~202
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
