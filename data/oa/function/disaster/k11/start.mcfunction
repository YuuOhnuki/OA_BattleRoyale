# 3種類の隊列（各12匹、1.9.308 からすべて2列×6行）：突撃隊とすれ違い隊を1隊ずつ、別々の生存者のそばに出す（動きはプラグイン）。
# 追いかける隊列（2列6行）は従来どおり生存者ごと（ブタの上限 cfg.pig_cap、既定30匹で最大2隊。上限は追いかける隊列だけに数える）。
scoreboard players add @a br.dpig 0
execute as @a[tag=br.alive,gamemode=!spectator,sort=random,limit=1] at @s run function oa:disaster/k11/spawn_special
execute as @a[tag=br.alive,gamemode=!spectator,sort=random] at @s run function oa:disaster/k11/spawn_for
