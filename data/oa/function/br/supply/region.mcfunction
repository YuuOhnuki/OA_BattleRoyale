execute store result score #cx br.tmp run data get storage oa:br center.x
execute store result score #cz br.tmp run data get storage oa:br center.z
scoreboard players operation #rx br.tmp = #mx br.tmp
scoreboard players operation #rx br.tmp -= #cx br.tmp
scoreboard players operation #rz br.tmp = #mz br.tmp
scoreboard players operation #rz br.tmp -= #cz br.tmp
execute if score #map oa.mapid matches 1 run return run function oa:maps/nether/supply_region
execute if score #map oa.mapid matches 2 run return run function oa:maps/cave/supply_region
execute if score #map oa.mapid matches 3 run return run function oa:maps/sky/supply_region
execute if score #map oa.mapid matches 4 run return run function oa:maps/end/supply_region
# 1.9.305：地上も新しい会場の地名（scripts/build_map_br.py が書く maps/br/supply_region）
function oa:maps/br/supply_region
