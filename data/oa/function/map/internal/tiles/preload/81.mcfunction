execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h82_0 oa.map2 run forceload query ~-122 ~118
execute store success score #h82_1 oa.map2 run forceload query ~-122 ~128
execute store success score #h82_2 oa.map2 run forceload query ~-122 ~144
execute store success score #h82_3 oa.map2 run forceload query ~-112 ~118
execute store success score #h82_4 oa.map2 run forceload query ~-112 ~128
execute store success score #h82_5 oa.map2 run forceload query ~-112 ~144
execute store success score #h82_6 oa.map2 run forceload query ~-96 ~118
execute store success score #h82_7 oa.map2 run forceload query ~-96 ~128
execute store success score #h82_8 oa.map2 run forceload query ~-96 ~144
forceload add ~-122 ~118 ~-83 ~157
forceload add ~-162 ~118 ~-123 ~157
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
