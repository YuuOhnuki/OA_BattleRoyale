execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h44_0 oa.map2 run forceload query ~-42 ~-42
execute store success score #h44_1 oa.map2 run forceload query ~-42 ~-32
execute store success score #h44_2 oa.map2 run forceload query ~-42 ~-16
execute store success score #h44_3 oa.map2 run forceload query ~-32 ~-42
execute store success score #h44_4 oa.map2 run forceload query ~-32 ~-32
execute store success score #h44_5 oa.map2 run forceload query ~-32 ~-16
execute store success score #h44_6 oa.map2 run forceload query ~-16 ~-42
execute store success score #h44_7 oa.map2 run forceload query ~-16 ~-32
execute store success score #h44_8 oa.map2 run forceload query ~-16 ~-16
forceload add ~-42 ~-42 ~-3 ~-3
forceload add ~-82 ~-42 ~-43 ~-3
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
