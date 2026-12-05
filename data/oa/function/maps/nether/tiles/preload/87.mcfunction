execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h88_0 oa.map2 run forceload query ~118 ~118
execute store success score #h88_1 oa.map2 run forceload query ~118 ~128
execute store success score #h88_2 oa.map2 run forceload query ~118 ~144
execute store success score #h88_3 oa.map2 run forceload query ~128 ~118
execute store success score #h88_4 oa.map2 run forceload query ~128 ~128
execute store success score #h88_5 oa.map2 run forceload query ~128 ~144
execute store success score #h88_6 oa.map2 run forceload query ~144 ~118
execute store success score #h88_7 oa.map2 run forceload query ~144 ~128
execute store success score #h88_8 oa.map2 run forceload query ~144 ~144
forceload add ~118 ~118 ~157 ~157
forceload add ~78 ~118 ~117 ~157
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
