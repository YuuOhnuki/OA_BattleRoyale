execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h48_0 oa.map2 run forceload query ~118 ~-42
execute store success score #h48_1 oa.map2 run forceload query ~118 ~-32
execute store success score #h48_2 oa.map2 run forceload query ~118 ~-16
execute store success score #h48_3 oa.map2 run forceload query ~128 ~-42
execute store success score #h48_4 oa.map2 run forceload query ~128 ~-32
execute store success score #h48_5 oa.map2 run forceload query ~128 ~-16
execute store success score #h48_6 oa.map2 run forceload query ~144 ~-42
execute store success score #h48_7 oa.map2 run forceload query ~144 ~-32
execute store success score #h48_8 oa.map2 run forceload query ~144 ~-16
forceload add ~118 ~-42 ~157 ~-3
forceload add ~78 ~-42 ~117 ~-3
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
