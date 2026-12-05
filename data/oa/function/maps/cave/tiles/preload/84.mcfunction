execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h85_0 oa.map2 run forceload query ~-2 ~118
execute store success score #h85_1 oa.map2 run forceload query ~-2 ~128
execute store success score #h85_2 oa.map2 run forceload query ~-2 ~144
execute store success score #h85_3 oa.map2 run forceload query ~0 ~118
execute store success score #h85_4 oa.map2 run forceload query ~0 ~128
execute store success score #h85_5 oa.map2 run forceload query ~0 ~144
execute store success score #h85_6 oa.map2 run forceload query ~16 ~118
execute store success score #h85_7 oa.map2 run forceload query ~16 ~128
execute store success score #h85_8 oa.map2 run forceload query ~16 ~144
execute store success score #h85_9 oa.map2 run forceload query ~32 ~118
execute store success score #h85_10 oa.map2 run forceload query ~32 ~128
execute store success score #h85_11 oa.map2 run forceload query ~32 ~144
forceload add ~-2 ~118 ~37 ~157
forceload add ~-42 ~118 ~-3 ~157
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
