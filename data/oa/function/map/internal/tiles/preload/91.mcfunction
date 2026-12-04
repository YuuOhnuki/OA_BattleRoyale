execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~-160 ~160
execute store success score #had1 oa.map2 run forceload query ~-160 ~176
execute store success score #had2 oa.map2 run forceload query ~-160 ~192
execute store success score #had3 oa.map2 run forceload query ~-144 ~160
execute store success score #had4 oa.map2 run forceload query ~-144 ~176
execute store success score #had5 oa.map2 run forceload query ~-144 ~192
execute store success score #had6 oa.map2 run forceload query ~-128 ~160
execute store success score #had7 oa.map2 run forceload query ~-128 ~176
execute store success score #had8 oa.map2 run forceload query ~-128 ~192
forceload add ~-160 ~160 ~-121 ~200
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
