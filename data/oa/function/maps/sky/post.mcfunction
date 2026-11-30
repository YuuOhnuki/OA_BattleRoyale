# 生成: scripts/build_map_sky.py（直接編集しない）。会場の生成完了後に呼ばれる（中央の開始地点・地点名。そのあと、まわりの島を置く）
data modify storage oa:spawn_points dim set value "oa:br_sky"
data modify storage oa:spawn_points points set value [{x:20.5d,y:81.0d,z:8.5d},{x:8.5d,y:81.0d,z:20.5d},{x:-8.5d,y:81.0d,z:20.5d},{x:-20.5d,y:81.0d,z:8.5d},{x:-20.5d,y:81.0d,z:-8.5d},{x:-8.5d,y:81.0d,z:-20.5d},{x:8.5d,y:81.0d,z:-20.5d},{x:20.5d,y:81.0d,z:-8.5d},{x:1.5d,y:81.0d,z:49.5d},{x:53.5d,y:81.0d,z:9.5d},{x:-47.5d,y:81.0d,z:29.5d},{x:50.5d,y:81.0d,z:-26.5d},{x:-24.5d,y:81.0d,z:38.5d},{x:48.5d,y:83.0d,z:27.5d},{x:-45.5d,y:81.0d,z:17.5d},{x:5.5d,y:81.0d,z:-43.5d},{x:39.5d,y:81.0d,z:-10.5d},{x:48.5d,y:81.0d,z:-17.5d}]
function oa:maps/sky/layout
function oa:maps/sky/isles/begin
