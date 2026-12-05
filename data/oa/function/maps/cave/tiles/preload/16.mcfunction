execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h17_0 oa.map2 run forceload query ~78 ~-162
execute store success score #h17_1 oa.map2 run forceload query ~78 ~-160
execute store success score #h17_2 oa.map2 run forceload query ~78 ~-144
execute store success score #h17_3 oa.map2 run forceload query ~78 ~-128
execute store success score #h17_4 oa.map2 run forceload query ~80 ~-162
execute store success score #h17_5 oa.map2 run forceload query ~80 ~-160
execute store success score #h17_6 oa.map2 run forceload query ~80 ~-144
execute store success score #h17_7 oa.map2 run forceload query ~80 ~-128
execute store success score #h17_8 oa.map2 run forceload query ~96 ~-162
execute store success score #h17_9 oa.map2 run forceload query ~96 ~-160
execute store success score #h17_10 oa.map2 run forceload query ~96 ~-144
execute store success score #h17_11 oa.map2 run forceload query ~96 ~-128
execute store success score #h17_12 oa.map2 run forceload query ~112 ~-162
execute store success score #h17_13 oa.map2 run forceload query ~112 ~-160
execute store success score #h17_14 oa.map2 run forceload query ~112 ~-144
execute store success score #h17_15 oa.map2 run forceload query ~112 ~-128
forceload add ~78 ~-162 ~117 ~-123
forceload add ~38 ~-162 ~77 ~-123
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
