execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~158 ~78
execute store success score #had1 oa.map2 run forceload query ~158 ~80
execute store success score #had2 oa.map2 run forceload query ~158 ~96
execute store success score #had3 oa.map2 run forceload query ~158 ~112
execute store success score #had4 oa.map2 run forceload query ~160 ~78
execute store success score #had5 oa.map2 run forceload query ~160 ~80
execute store success score #had6 oa.map2 run forceload query ~160 ~96
execute store success score #had7 oa.map2 run forceload query ~160 ~112
execute store success score #had8 oa.map2 run forceload query ~176 ~78
execute store success score #had9 oa.map2 run forceload query ~176 ~80
execute store success score #had10 oa.map2 run forceload query ~176 ~96
execute store success score #had11 oa.map2 run forceload query ~176 ~112
execute store success score #had12 oa.map2 run forceload query ~192 ~78
execute store success score #had13 oa.map2 run forceload query ~192 ~80
execute store success score #had14 oa.map2 run forceload query ~192 ~96
execute store success score #had15 oa.map2 run forceload query ~192 ~112
forceload add ~158 ~78 ~202 ~117
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
