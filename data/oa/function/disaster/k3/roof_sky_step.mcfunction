scoreboard players add #roof_n br.tmp 1
execute if score #roof_n br.tmp matches 41.. run return 0
execute unless block ~ ~ ~ #oa:roof_through run return run scoreboard players set #roof br.tmp 1
execute positioned ~ ~1 ~ run function oa:disaster/k3/roof_sky_step
