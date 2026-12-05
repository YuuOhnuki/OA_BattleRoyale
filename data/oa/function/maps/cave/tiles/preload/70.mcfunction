execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h71_0 oa.map2 run forceload query ~-162 ~78
execute store success score #h71_1 oa.map2 run forceload query ~-162 ~80
execute store success score #h71_2 oa.map2 run forceload query ~-162 ~96
execute store success score #h71_3 oa.map2 run forceload query ~-162 ~112
execute store success score #h71_4 oa.map2 run forceload query ~-160 ~78
execute store success score #h71_5 oa.map2 run forceload query ~-160 ~80
execute store success score #h71_6 oa.map2 run forceload query ~-160 ~96
execute store success score #h71_7 oa.map2 run forceload query ~-160 ~112
execute store success score #h71_8 oa.map2 run forceload query ~-144 ~78
execute store success score #h71_9 oa.map2 run forceload query ~-144 ~80
execute store success score #h71_10 oa.map2 run forceload query ~-144 ~96
execute store success score #h71_11 oa.map2 run forceload query ~-144 ~112
execute store success score #h71_12 oa.map2 run forceload query ~-128 ~78
execute store success score #h71_13 oa.map2 run forceload query ~-128 ~80
execute store success score #h71_14 oa.map2 run forceload query ~-128 ~96
execute store success score #h71_15 oa.map2 run forceload query ~-128 ~112
forceload add ~-162 ~78 ~-123 ~117
forceload add ~-202 ~78 ~-163 ~117
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
