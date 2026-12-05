execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h51_0 oa.map2 run forceload query ~-162 ~-2
execute store success score #h51_1 oa.map2 run forceload query ~-162 ~0
execute store success score #h51_2 oa.map2 run forceload query ~-162 ~16
execute store success score #h51_3 oa.map2 run forceload query ~-162 ~32
execute store success score #h51_4 oa.map2 run forceload query ~-160 ~-2
execute store success score #h51_5 oa.map2 run forceload query ~-160 ~0
execute store success score #h51_6 oa.map2 run forceload query ~-160 ~16
execute store success score #h51_7 oa.map2 run forceload query ~-160 ~32
execute store success score #h51_8 oa.map2 run forceload query ~-144 ~-2
execute store success score #h51_9 oa.map2 run forceload query ~-144 ~0
execute store success score #h51_10 oa.map2 run forceload query ~-144 ~16
execute store success score #h51_11 oa.map2 run forceload query ~-144 ~32
execute store success score #h51_12 oa.map2 run forceload query ~-128 ~-2
execute store success score #h51_13 oa.map2 run forceload query ~-128 ~0
execute store success score #h51_14 oa.map2 run forceload query ~-128 ~16
execute store success score #h51_15 oa.map2 run forceload query ~-128 ~32
forceload add ~-162 ~-2 ~-123 ~37
forceload add ~-202 ~-2 ~-163 ~37
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
