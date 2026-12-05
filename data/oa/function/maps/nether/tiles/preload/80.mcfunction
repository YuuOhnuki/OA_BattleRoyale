execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
execute store success score #h81_0 oa.map2 run forceload query ~-162 ~118
execute store success score #h81_1 oa.map2 run forceload query ~-162 ~128
execute store success score #h81_2 oa.map2 run forceload query ~-162 ~144
execute store success score #h81_3 oa.map2 run forceload query ~-160 ~118
execute store success score #h81_4 oa.map2 run forceload query ~-160 ~128
execute store success score #h81_5 oa.map2 run forceload query ~-160 ~144
execute store success score #h81_6 oa.map2 run forceload query ~-144 ~118
execute store success score #h81_7 oa.map2 run forceload query ~-144 ~128
execute store success score #h81_8 oa.map2 run forceload query ~-144 ~144
execute store success score #h81_9 oa.map2 run forceload query ~-128 ~118
execute store success score #h81_10 oa.map2 run forceload query ~-128 ~128
execute store success score #h81_11 oa.map2 run forceload query ~-128 ~144
forceload add ~-162 ~118 ~-123 ~157
forceload add ~-202 ~118 ~-163 ~157
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
