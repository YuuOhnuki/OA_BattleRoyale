execute if score #mode oa.map2 matches 2 run return run function oa:map/internal/job/skip_water
forceload add ~158 ~158 ~202 ~202
data modify storage oa_map2:job holding set value 1b
function oa:map/internal/job/wait
