execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h19_0 oa.map2 run forceload query ~158 ~-162
execute store success score #h19_1 oa.map2 run forceload query ~158 ~-160
execute store success score #h19_2 oa.map2 run forceload query ~158 ~-144
execute store success score #h19_3 oa.map2 run forceload query ~158 ~-128
execute store success score #h19_4 oa.map2 run forceload query ~160 ~-162
execute store success score #h19_5 oa.map2 run forceload query ~160 ~-160
execute store success score #h19_6 oa.map2 run forceload query ~160 ~-144
execute store success score #h19_7 oa.map2 run forceload query ~160 ~-128
execute store success score #h19_8 oa.map2 run forceload query ~176 ~-162
execute store success score #h19_9 oa.map2 run forceload query ~176 ~-160
execute store success score #h19_10 oa.map2 run forceload query ~176 ~-144
execute store success score #h19_11 oa.map2 run forceload query ~176 ~-128
execute store success score #h19_12 oa.map2 run forceload query ~192 ~-162
execute store success score #h19_13 oa.map2 run forceload query ~192 ~-160
execute store success score #h19_14 oa.map2 run forceload query ~192 ~-144
execute store success score #h19_15 oa.map2 run forceload query ~192 ~-128
forceload add ~158 ~-162 ~202 ~-123
forceload add ~118 ~-162 ~157 ~-123
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
