execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h47_0 oa.map2 run forceload query ~78 ~-42
execute store success score #h47_1 oa.map2 run forceload query ~78 ~-32
execute store success score #h47_2 oa.map2 run forceload query ~78 ~-16
execute store success score #h47_3 oa.map2 run forceload query ~80 ~-42
execute store success score #h47_4 oa.map2 run forceload query ~80 ~-32
execute store success score #h47_5 oa.map2 run forceload query ~80 ~-16
execute store success score #h47_6 oa.map2 run forceload query ~96 ~-42
execute store success score #h47_7 oa.map2 run forceload query ~96 ~-32
execute store success score #h47_8 oa.map2 run forceload query ~96 ~-16
execute store success score #h47_9 oa.map2 run forceload query ~112 ~-42
execute store success score #h47_10 oa.map2 run forceload query ~112 ~-32
execute store success score #h47_11 oa.map2 run forceload query ~112 ~-16
forceload add ~78 ~-42 ~117 ~-3
forceload add ~38 ~-42 ~77 ~-3
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
