# 1.9.275：天空島の隕石群のダメージ（プレイヤーとして実行。引数 amount）。ガラスは屋根に数えない
function oa:disaster/k3/roof_sky
$execute if score #roof br.tmp matches 0 run damage @s $(amount) minecraft:explosion
