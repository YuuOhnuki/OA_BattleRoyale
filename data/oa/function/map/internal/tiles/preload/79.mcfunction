execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h80_0 oa.map2 run forceload query ~-202 ~118
execute store success score #h80_1 oa.map2 run forceload query ~-202 ~128
execute store success score #h80_2 oa.map2 run forceload query ~-202 ~144
execute store success score #h80_3 oa.map2 run forceload query ~-192 ~118
execute store success score #h80_4 oa.map2 run forceload query ~-192 ~128
execute store success score #h80_5 oa.map2 run forceload query ~-192 ~144
execute store success score #h80_6 oa.map2 run forceload query ~-176 ~118
execute store success score #h80_7 oa.map2 run forceload query ~-176 ~128
execute store success score #h80_8 oa.map2 run forceload query ~-176 ~144
forceload add ~-202 ~118 ~-163 ~157
forceload add ~158 ~78 ~202 ~117
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
