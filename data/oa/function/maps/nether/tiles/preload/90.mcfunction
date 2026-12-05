execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h91_0 oa.map2 run forceload query ~-162 ~158
execute store success score #h91_1 oa.map2 run forceload query ~-162 ~160
execute store success score #h91_2 oa.map2 run forceload query ~-162 ~176
execute store success score #h91_3 oa.map2 run forceload query ~-162 ~192
execute store success score #h91_4 oa.map2 run forceload query ~-160 ~158
execute store success score #h91_5 oa.map2 run forceload query ~-160 ~160
execute store success score #h91_6 oa.map2 run forceload query ~-160 ~176
execute store success score #h91_7 oa.map2 run forceload query ~-160 ~192
execute store success score #h91_8 oa.map2 run forceload query ~-144 ~158
execute store success score #h91_9 oa.map2 run forceload query ~-144 ~160
execute store success score #h91_10 oa.map2 run forceload query ~-144 ~176
execute store success score #h91_11 oa.map2 run forceload query ~-144 ~192
execute store success score #h91_12 oa.map2 run forceload query ~-128 ~158
execute store success score #h91_13 oa.map2 run forceload query ~-128 ~160
execute store success score #h91_14 oa.map2 run forceload query ~-128 ~176
execute store success score #h91_15 oa.map2 run forceload query ~-128 ~192
forceload add ~-162 ~158 ~-123 ~202
forceload add ~-202 ~158 ~-163 ~202
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
