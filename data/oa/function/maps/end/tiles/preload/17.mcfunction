execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #had0 oa.map2 run forceload query ~78 ~-162
execute store success score #had1 oa.map2 run forceload query ~78 ~-160
execute store success score #had2 oa.map2 run forceload query ~78 ~-144
execute store success score #had3 oa.map2 run forceload query ~78 ~-128
execute store success score #had4 oa.map2 run forceload query ~80 ~-162
execute store success score #had5 oa.map2 run forceload query ~80 ~-160
execute store success score #had6 oa.map2 run forceload query ~80 ~-144
execute store success score #had7 oa.map2 run forceload query ~80 ~-128
execute store success score #had8 oa.map2 run forceload query ~96 ~-162
execute store success score #had9 oa.map2 run forceload query ~96 ~-160
execute store success score #had10 oa.map2 run forceload query ~96 ~-144
execute store success score #had11 oa.map2 run forceload query ~96 ~-128
execute store success score #had12 oa.map2 run forceload query ~112 ~-162
execute store success score #had13 oa.map2 run forceload query ~112 ~-160
execute store success score #had14 oa.map2 run forceload query ~112 ~-144
execute store success score #had15 oa.map2 run forceload query ~112 ~-128
forceload add ~78 ~-162 ~117 ~-123
data modify storage oa_map2:job holding set value 1b
schedule function oa:map/internal/job/wait 1t replace
