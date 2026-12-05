# 1.9.307：追いかける隊列とは別の2隊（突撃隊・渦巻き隊）。1回の災害で各1隊。全体の上限（cfg.mob_cap）だけを守る（ブタの上限 cfg.pig_cap は追いかける隊列のもの）。
execute store result score #mob_all br.tmp if entity @e[tag=oa.dis_mob]
execute store result score #mob_capv br.tmp run data get storage oa:disaster cfg.mob_cap
scoreboard players add #mob_all br.tmp 12
execute if score #mob_all br.tmp <= #mob_capv br.tmp run function oa:disaster/k11/formation_sweep
execute store result score #mob_all br.tmp if entity @e[tag=oa.dis_mob]
scoreboard players add #mob_all br.tmp 12
execute if score #mob_all br.tmp <= #mob_capv br.tmp run function oa:disaster/k11/formation_orbit
