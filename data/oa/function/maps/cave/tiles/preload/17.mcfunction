execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h18_0 oa.map2 run forceload query ~118 ~-162
execute store success score #h18_1 oa.map2 run forceload query ~118 ~-160
execute store success score #h18_2 oa.map2 run forceload query ~118 ~-144
execute store success score #h18_3 oa.map2 run forceload query ~118 ~-128
execute store success score #h18_4 oa.map2 run forceload query ~128 ~-162
execute store success score #h18_5 oa.map2 run forceload query ~128 ~-160
execute store success score #h18_6 oa.map2 run forceload query ~128 ~-144
execute store success score #h18_7 oa.map2 run forceload query ~128 ~-128
execute store success score #h18_8 oa.map2 run forceload query ~144 ~-162
execute store success score #h18_9 oa.map2 run forceload query ~144 ~-160
execute store success score #h18_10 oa.map2 run forceload query ~144 ~-144
execute store success score #h18_11 oa.map2 run forceload query ~144 ~-128
forceload add ~118 ~-162 ~157 ~-123
forceload add ~78 ~-162 ~117 ~-123
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
