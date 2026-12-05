execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h89_0 oa.map2 run forceload query ~158 ~118
execute store success score #h89_1 oa.map2 run forceload query ~158 ~128
execute store success score #h89_2 oa.map2 run forceload query ~158 ~144
execute store success score #h89_3 oa.map2 run forceload query ~160 ~118
execute store success score #h89_4 oa.map2 run forceload query ~160 ~128
execute store success score #h89_5 oa.map2 run forceload query ~160 ~144
execute store success score #h89_6 oa.map2 run forceload query ~176 ~118
execute store success score #h89_7 oa.map2 run forceload query ~176 ~128
execute store success score #h89_8 oa.map2 run forceload query ~176 ~144
execute store success score #h89_9 oa.map2 run forceload query ~192 ~118
execute store success score #h89_10 oa.map2 run forceload query ~192 ~128
execute store success score #h89_11 oa.map2 run forceload query ~192 ~144
forceload add ~158 ~118 ~202 ~157
forceload add ~118 ~118 ~157 ~157
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
