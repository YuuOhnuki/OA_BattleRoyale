$function oa:map/select {key:"$(key)"}
$execute unless data storage oa:maps {current:"$(key)"} run return run function oa:map/internal/rebuild_all/fail
execute if score #state oa.map2 matches 0 run function oa:map/create
execute unless score #state oa.map2 matches 0 unless data storage oa_map2:job {working:1b} unless score #busy oa.template matches 1 run function oa:map/rebuild
schedule function oa:map/internal/rebuild_all/wait 40t replace
