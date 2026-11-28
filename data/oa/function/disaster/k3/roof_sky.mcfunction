# 1.9.275：天空島の隕石群の屋根の判定（プレイヤーとして実行）。島のガラスの半球は最上面になるので、ふつうの判定（最上面）では全員が屋根の下になっていた。
# 頭の上を40ブロックまで1つずつ調べ、空気・ガラス・板ガラス（#oa:roof_through）以外があれば屋根の下（#roof br.tmp=1）
scoreboard players set #roof br.tmp 0
scoreboard players set #roof_n br.tmp 0
execute positioned ~ ~2 ~ run function oa:disaster/k3/roof_sky_step
