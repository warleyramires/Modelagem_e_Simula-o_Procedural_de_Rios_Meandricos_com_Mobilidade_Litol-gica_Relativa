# Relatório do benchmark comparativo

## Configuração

| Campo | Valor |
| --- | --- |
| `benchmark_version` | `1` |
| `baseline_commit` | `c86c93a` |
| `modified_commit` | `88e1f9c43b0922a690e6b7813a9bcd0a1410ccae` |
| `repetitions` | `3` |
| `compiler` | `g++ (Alpine 15.2.0) 15.2.0` |
| `flags` | `-std=c++17 -O2` |
| `system` | `Linux 6.18.58.1-microsoft-standard-WSL2 x86_64 Linux` |

Foram usadas três variantes, 6 cenários, 4 quantidades de passos e 3 repetições por combinação.
Os tempos estão em nanossegundos e foram medidos apenas durante os passos da simulação.

## Resultados de tempo

| Variante | Cenário | Passos | Amostras | Mediana (ns) | p95 (ns) | Desvio (ns) | Overhead vs original | Overhead vs neutro | Speedup |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| modificado_litologico | avulsao | 500 | 3 | 1689598661.00 | 1691398358.00 | 2745254.04 | 0.76% | 1.03% | 0.9924x |
| modificado_litologico | avulsao | 750 | 3 | 3020234028.00 | 3120076603.00 | 170783049.01 | 0.05% | -0.87% | 0.9995x |
| modificado_litologico | avulsao | 1000 | 3 | 4567237960.00 | 5381696531.00 | 386836643.69 | -0.93% | -0.81% | 1.0094x |
| modificado_litologico | avulsao | 1500 | 3 | 8475554081.00 | 8750026207.00 | 258540645.57 | -0.39% | 2.96% | 1.0040x |
| modificado_litologico | litologia_plana | 500 | 3 | 1834079925.00 | 1854241827.00 | 21677818.08 | -12.52% | 10.64% | 1.1431x |
| modificado_litologico | litologia_plana | 750 | 3 | 3202165513.00 | 3259667507.00 | 103654819.98 | -5.71% | 3.29% | 1.0605x |
| modificado_litologico | litologia_plana | 1000 | 3 | 4531160178.00 | 4664055682.00 | 86558532.37 | -5.82% | -6.69% | 1.0618x |
| modificado_litologico | litologia_plana | 1500 | 3 | 7465737883.00 | 7760114169.00 | 169655093.62 | -12.19% | -6.90% | 1.1388x |
| modificado_litologico | plano | 500 | 3 | 1690287936.00 | 1695896791.00 | 19783687.03 | 1.57% | -0.92% | 0.9846x |
| modificado_litologico | plano | 750 | 3 | 3151274703.00 | 3198980384.00 | 80585435.50 | 1.44% | 0.89% | 0.9858x |
| modificado_litologico | plano | 1000 | 3 | 5020978381.00 | 5296210507.00 | 337506040.49 | 4.42% | 3.19% | 0.9577x |
| modificado_litologico | plano | 1500 | 3 | 8404408831.00 | 8700122614.00 | 357644494.18 | -1.58% | 5.03% | 1.0161x |
| modificado_litologico | relevo_litologia | 500 | 3 | 3052246784.00 | 5907465532.00 | 1501334480.80 | 33.24% | 27.97% | 0.7505x |
| modificado_litologico | relevo_litologia | 750 | 3 | 5395147245.00 | 8133692491.00 | 1369339229.62 | 18.87% | 20.34% | 0.8412x |
| modificado_litologico | relevo_litologia | 1000 | 3 | 8112120451.00 | 10731620405.00 | 1279591219.94 | 15.29% | 17.08% | 0.8674x |
| modificado_litologico | relevo_litologia | 1500 | 3 | 13118361591.00 | 15984317857.00 | 1371105539.50 | 9.88% | 10.14% | 0.9100x |
| modificado_litologico | rio_real | 500 | 3 | 25267772520.00 | 26061045393.00 | 764189563.27 | 12.89% | 12.46% | 0.8858x |
| modificado_litologico | rio_real | 750 | 3 | 38902927540.00 | 40183208691.00 | 1075440540.19 | 7.95% | 7.88% | 0.9264x |
| modificado_litologico | rio_real | 1000 | 3 | 53063230112.00 | 53292650370.00 | 878186278.97 | 7.23% | 8.19% | 0.9325x |
| modificado_litologico | rio_real | 1500 | 3 | 83032957022.00 | 86621926812.00 | 2346031854.93 | 8.69% | 8.78% | 0.9200x |
| modificado_litologico | terreno | 500 | 3 | 2970001669.00 | 7405924429.00 | 2249956318.62 | 44.73% | 48.70% | 0.6910x |
| modificado_litologico | terreno | 750 | 3 | 5343819233.00 | 10210837087.00 | 2555762728.07 | 33.59% | 31.78% | 0.7486x |
| modificado_litologico | terreno | 1000 | 3 | 8093442276.00 | 12270518348.00 | 2439112731.93 | 22.00% | 21.48% | 0.8197x |
| modificado_litologico | terreno | 1500 | 3 | 12745188641.00 | 17173727517.00 | 2168422442.18 | 5.11% | -2.00% | 0.9514x |
| modificado_neutro | avulsao | 500 | 3 | 1672426151.00 | 1683243701.00 | 46215198.00 | -0.26% | 0.00% | 1.0026x |
| modificado_neutro | avulsao | 750 | 3 | 3046783431.00 | 3105120552.00 | 161061386.41 | 0.93% | 0.00% | 0.9908x |
| modificado_neutro | avulsao | 1000 | 3 | 4604394872.00 | 5345037279.00 | 370179186.73 | -0.12% | 0.00% | 1.0012x |
| modificado_neutro | avulsao | 1500 | 3 | 8232005717.00 | 8728343033.00 | 350892432.83 | -3.26% | 0.00% | 1.0337x |
| modificado_neutro | litologia_plana | 500 | 3 | 1657735452.00 | 1677828567.00 | 11133699.82 | -20.93% | 0.00% | 1.2647x |
| modificado_neutro | litologia_plana | 750 | 3 | 3100045573.00 | 3266146400.00 | 103891416.31 | -8.71% | 0.00% | 1.0954x |
| modificado_neutro | litologia_plana | 1000 | 3 | 4855853820.00 | 5300758096.00 | 268568785.56 | 0.93% | 0.00% | 0.9908x |
| modificado_neutro | litologia_plana | 1500 | 3 | 8019020167.00 | 8640602438.00 | 319359724.34 | -5.68% | 0.00% | 1.0602x |
| modificado_neutro | plano | 500 | 3 | 1705905641.00 | 1720492887.00 | 29187939.70 | 2.51% | 0.00% | 0.9756x |
| modificado_neutro | plano | 750 | 3 | 3123386844.00 | 3183923263.00 | 89671815.23 | 0.54% | 0.00% | 0.9946x |
| modificado_neutro | plano | 1000 | 3 | 4865532411.00 | 5292627807.00 | 266344025.58 | 1.19% | 0.00% | 0.9883x |
| modificado_neutro | plano | 1500 | 3 | 8002139016.00 | 8612503189.00 | 303782159.07 | -6.29% | 0.00% | 1.0672x |
| modificado_neutro | relevo_litologia | 500 | 3 | 2385206397.00 | 5547457800.00 | 1586440805.09 | 4.12% | 0.00% | 0.9604x |
| modificado_neutro | relevo_litologia | 750 | 3 | 4483227227.00 | 7746666779.00 | 1658833230.46 | -1.22% | 0.00% | 1.0123x |
| modificado_neutro | relevo_litologia | 1000 | 3 | 6928563821.00 | 10569604490.00 | 1852074114.79 | -1.53% | 0.00% | 1.0155x |
| modificado_neutro | relevo_litologia | 1500 | 3 | 11911128651.00 | 17724350868.00 | 2781518219.06 | -0.23% | 0.00% | 1.0023x |
| modificado_neutro | rio_real | 500 | 3 | 22468957025.00 | 22718239738.00 | 196777110.14 | 0.38% | 0.00% | 0.9962x |
| modificado_neutro | rio_real | 750 | 3 | 36061867910.00 | 37760743383.00 | 1022402777.11 | 0.06% | 0.00% | 0.9994x |
| modificado_neutro | rio_real | 1000 | 3 | 49047342396.00 | 51544761636.00 | 1287819386.36 | -0.88% | 0.00% | 1.0089x |
| modificado_neutro | rio_real | 1500 | 3 | 76331836721.00 | 78877083959.00 | 1592632095.89 | -0.08% | 0.00% | 1.0008x |
| modificado_neutro | terreno | 500 | 3 | 1997364601.00 | 6908435713.00 | 2329752811.94 | -2.67% | 0.00% | 1.0274x |
| modificado_neutro | terreno | 750 | 3 | 4055105797.00 | 9593881044.00 | 2624827193.19 | 1.37% | 0.00% | 0.9864x |
| modificado_neutro | terreno | 1000 | 3 | 6662263953.00 | 12393536487.00 | 2703562036.78 | 0.43% | 0.00% | 0.9958x |
| modificado_neutro | terreno | 1500 | 3 | 13005228930.00 | 18943989307.00 | 3108308819.21 | 7.25% | 0.00% | 0.9324x |
| original | avulsao | 500 | 3 | 1676808970.00 | 1684679660.00 | 16680820.25 | 0.00% | 0.26% | 1.0000x |
| original | avulsao | 750 | 3 | 3018651939.00 | 3114985925.00 | 160752519.68 | 0.00% | -0.92% | 1.0000x |
| original | avulsao | 1000 | 3 | 4610064470.00 | 5361763295.00 | 412998149.07 | 0.00% | 0.12% | 1.0000x |
| original | avulsao | 1500 | 3 | 8509071156.00 | 8892287079.00 | 225083072.19 | 0.00% | 3.37% | 1.0000x |
| original | litologia_plana | 500 | 3 | 2096456312.00 | 2166117794.00 | 218447964.37 | 0.00% | 26.47% | 1.0000x |
| original | litologia_plana | 750 | 3 | 3395940185.00 | 3564563021.00 | 176818621.71 | 0.00% | 9.54% | 1.0000x |
| original | litologia_plana | 1000 | 3 | 4811157087.00 | 5306239443.00 | 274296149.72 | 0.00% | -0.92% | 1.0000x |
| original | litologia_plana | 1500 | 3 | 8502165065.00 | 8796363043.00 | 335897358.98 | 0.00% | 6.02% | 1.0000x |
| original | plano | 500 | 3 | 1664207597.00 | 1685213447.00 | 12301344.08 | 0.00% | -2.44% | 1.0000x |
| original | plano | 750 | 3 | 3106469454.00 | 3214046668.00 | 113604251.95 | 0.00% | -0.54% | 1.0000x |
| original | plano | 1000 | 3 | 4808482801.00 | 5616217102.00 | 389704137.73 | 0.00% | -1.17% | 1.0000x |
| original | plano | 1500 | 3 | 8539683564.00 | 8761449309.00 | 343028655.01 | 0.00% | 6.72% | 1.0000x |
| original | relevo_litologia | 500 | 3 | 2290856466.00 | 5513986391.00 | 1609085956.12 | 0.00% | -3.96% | 1.0000x |
| original | relevo_litologia | 750 | 3 | 4538572365.00 | 7749374675.00 | 1671645996.78 | 0.00% | 1.23% | 1.0000x |
| original | relevo_litologia | 1000 | 3 | 7036114500.00 | 10469841787.00 | 1780021389.61 | 0.00% | 1.55% | 1.0000x |
| original | relevo_litologia | 1500 | 3 | 11938319255.00 | 17929524198.00 | 3125630725.44 | 0.00% | 0.23% | 1.0000x |
| original | rio_real | 500 | 3 | 22382826251.00 | 22750915635.00 | 191375105.86 | 0.00% | -0.38% | 1.0000x |
| original | rio_real | 750 | 3 | 36039411014.00 | 37733471806.00 | 927232704.90 | 0.00% | -0.06% | 1.0000x |
| original | rio_real | 1000 | 3 | 49483539824.00 | 51847139565.00 | 1355071542.44 | 0.00% | 0.89% | 1.0000x |
| original | rio_real | 1500 | 3 | 76393255580.00 | 80579078322.00 | 2492836970.16 | 0.00% | 0.08% | 1.0000x |
| original | terreno | 500 | 3 | 2052136088.00 | 7030591749.00 | 2369190050.81 | 0.00% | 2.74% | 1.0000x |
| original | terreno | 750 | 3 | 4000117662.00 | 9628825856.00 | 2656660207.12 | 0.00% | -1.36% | 1.0000x |
| original | terreno | 1000 | 3 | 6633964342.00 | 12336346386.00 | 2718282930.68 | 0.00% | -0.42% | 1.0000x |
| original | terreno | 1500 | 3 | 12126135310.00 | 19650134488.00 | 3628953363.93 | 0.00% | -6.76% | 1.0000x |

## Resultados geométricos

| Variante | Cenário | Passos | Sinuosidade média | Desvio da sinuosidade | Deslocamento lateral médio | Erro do centerline | Valores inválidos |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| modificado_litologico | avulsao | 500 | 2.19090148 | 0.12456876 | 6030.22399434 | n/a | 0 |
| modificado_litologico | avulsao | 750 | 2.69874420 | 0.15256518 | 7596.94807394 | n/a | 0 |
| modificado_litologico | avulsao | 1000 | 2.81880471 | 0.45010948 | 6674.22357244 | n/a | 0 |
| modificado_litologico | avulsao | 1500 | 2.61694354 | 0.14913908 | 6295.77547614 | n/a | 0 |
| modificado_litologico | litologia_plana | 500 | 2.59012842 | 0.09101371 | 5844.99944383 | n/a | 0 |
| modificado_litologico | litologia_plana | 750 | 2.59160100 | 0.09497664 | 5991.99173606 | n/a | 0 |
| modificado_litologico | litologia_plana | 1000 | 2.86313571 | 0.33278984 | 6311.10620422 | n/a | 0 |
| modificado_litologico | litologia_plana | 1500 | 2.71318368 | 0.25077054 | 6884.37373393 | n/a | 0 |
| modificado_litologico | plano | 500 | 2.26236896 | 0.01194503 | 5989.28225912 | n/a | 0 |
| modificado_litologico | plano | 750 | 2.92530517 | 0.48245060 | 7506.94292962 | n/a | 0 |
| modificado_litologico | plano | 1000 | 3.06157468 | 0.28545319 | 7370.30702277 | n/a | 0 |
| modificado_litologico | plano | 1500 | 2.68358004 | 0.23143415 | 6665.06957777 | n/a | 0 |
| modificado_litologico | relevo_litologia | 500 | 2.60274098 | 0.12662190 | 7777.13674552 | n/a | 0 |
| modificado_litologico | relevo_litologia | 750 | 2.79917775 | 0.26218939 | 7236.28322154 | n/a | 0 |
| modificado_litologico | relevo_litologia | 1000 | 2.89563362 | 0.26097239 | 8474.27980822 | n/a | 0 |
| modificado_litologico | relevo_litologia | 1500 | 3.02339815 | 0.26911992 | 9874.84872489 | n/a | 0 |
| modificado_litologico | rio_real | 500 | 3.79537128 | 0.22711045 | 22344.34492028 | n/a | 0 |
| modificado_litologico | rio_real | 750 | 3.40979588 | 0.14635961 | 23021.79035337 | n/a | 0 |
| modificado_litologico | rio_real | 1000 | 3.43906567 | 0.16699147 | 21339.77060252 | n/a | 0 |
| modificado_litologico | rio_real | 1500 | 3.80510602 | 0.08442703 | 22438.79127615 | n/a | 0 |
| modificado_litologico | terreno | 500 | 2.43080689 | 0.30149775 | 7028.71901658 | n/a | 0 |
| modificado_litologico | terreno | 750 | 2.40618076 | 0.26093494 | 7169.25427153 | n/a | 0 |
| modificado_litologico | terreno | 1000 | 2.48210416 | 0.06629511 | 7317.23253712 | n/a | 0 |
| modificado_litologico | terreno | 1500 | 2.77177040 | 0.27923646 | 7453.15529686 | n/a | 0 |
| modificado_neutro | avulsao | 500 | 2.19090148 | 0.12456876 | 6030.22399434 | n/a | 0 |
| modificado_neutro | avulsao | 750 | 2.69874420 | 0.15256518 | 7596.94807394 | n/a | 0 |
| modificado_neutro | avulsao | 1000 | 2.71006218 | 0.36664052 | 6520.62197421 | n/a | 0 |
| modificado_neutro | avulsao | 1500 | 2.92195029 | 0.19948095 | 7339.38024251 | n/a | 0 |
| modificado_neutro | litologia_plana | 500 | 2.26236896 | 0.01194503 | 5989.28225912 | n/a | 0 |
| modificado_neutro | litologia_plana | 750 | 2.92530517 | 0.48245060 | 7506.94292962 | n/a | 0 |
| modificado_neutro | litologia_plana | 1000 | 2.69131417 | 0.38278833 | 6417.02563688 | n/a | 0 |
| modificado_neutro | litologia_plana | 1500 | 2.72581004 | 0.29089206 | 7065.54153739 | n/a | 0 |
| modificado_neutro | plano | 500 | 2.26236896 | 0.01194503 | 5989.28225912 | n/a | 0 |
| modificado_neutro | plano | 750 | 2.92530517 | 0.48245060 | 7506.94292962 | n/a | 0 |
| modificado_neutro | plano | 1000 | 2.69131417 | 0.38278833 | 6417.02563688 | n/a | 0 |
| modificado_neutro | plano | 1500 | 2.72581004 | 0.29089206 | 7065.54153739 | n/a | 0 |
| modificado_neutro | relevo_litologia | 500 | 2.18550965 | 0.16094222 | 7007.20516856 | n/a | 0 |
| modificado_neutro | relevo_litologia | 750 | 2.74752294 | 0.27908928 | 8412.52154824 | n/a | 0 |
| modificado_neutro | relevo_litologia | 1000 | 2.92381629 | 0.32508040 | 9108.55278759 | n/a | 0 |
| modificado_neutro | relevo_litologia | 1500 | 3.13556708 | 0.51543918 | 8733.10693942 | n/a | 0 |
| modificado_neutro | rio_real | 500 | 3.77955810 | 0.05944291 | 20566.23127942 | n/a | 0 |
| modificado_neutro | rio_real | 750 | 3.64620591 | 0.12412735 | 22648.84211580 | n/a | 0 |
| modificado_neutro | rio_real | 1000 | 3.55205318 | 0.07116913 | 21448.46063578 | n/a | 0 |
| modificado_neutro | rio_real | 1500 | 3.58889519 | 0.19552689 | 22093.17997943 | n/a | 0 |
| modificado_neutro | terreno | 500 | 2.32421775 | 0.27739071 | 7416.36831153 | n/a | 0 |
| modificado_neutro | terreno | 750 | 2.72236520 | 0.15028132 | 8776.89895312 | n/a | 0 |
| modificado_neutro | terreno | 1000 | 2.89039117 | 0.17027030 | 8526.69308410 | n/a | 0 |
| modificado_neutro | terreno | 1500 | 3.28929586 | 0.21117972 | 9322.67687249 | n/a | 0 |
| original | avulsao | 500 | 2.19090148 | 0.12456876 | 6030.22399436 | n/a | 0 |
| original | avulsao | 750 | 2.69874383 | 0.15256534 | 7596.94824236 | n/a | 0 |
| original | avulsao | 1000 | 2.74062182 | 0.53032652 | 6505.37492937 | n/a | 0 |
| original | avulsao | 1500 | 2.97624177 | 0.41242972 | 7881.49076740 | n/a | 0 |
| original | litologia_plana | 500 | 2.26236896 | 0.01194503 | 5989.28225913 | n/a | 0 |
| original | litologia_plana | 750 | 2.92518910 | 0.48231897 | 7506.49743120 | n/a | 0 |
| original | litologia_plana | 1000 | 2.96074713 | 0.37548398 | 6675.67184736 | n/a | 0 |
| original | litologia_plana | 1500 | 2.88858386 | 0.38929538 | 7235.08526821 | n/a | 0 |
| original | plano | 500 | 2.26236896 | 0.01194503 | 5989.28225913 | n/a | 0 |
| original | plano | 750 | 2.92518910 | 0.48231897 | 7506.49743120 | n/a | 0 |
| original | plano | 1000 | 2.96074713 | 0.37548398 | 6675.67184736 | n/a | 0 |
| original | plano | 1500 | 2.88858386 | 0.38929538 | 7235.08526821 | n/a | 0 |
| original | relevo_litologia | 500 | 2.18550965 | 0.16094222 | 7007.20516856 | n/a | 0 |
| original | relevo_litologia | 750 | 2.74752294 | 0.27908928 | 8412.52154823 | n/a | 0 |
| original | relevo_litologia | 1000 | 2.93660196 | 0.33308381 | 9104.88729768 | n/a | 0 |
| original | relevo_litologia | 1500 | 2.92445477 | 0.58816912 | 9028.90665909 | n/a | 0 |
| original | rio_real | 500 | 3.77955810 | 0.05944291 | 20566.23127942 | n/a | 0 |
| original | rio_real | 750 | 3.65459340 | 0.11223436 | 22785.70537871 | n/a | 0 |
| original | rio_real | 1000 | 3.46220760 | 0.27939214 | 21454.73549178 | n/a | 0 |
| original | rio_real | 1500 | 3.55825781 | 0.23612728 | 21979.86410767 | n/a | 0 |
| original | terreno | 500 | 2.32421775 | 0.27739071 | 7416.36831153 | n/a | 0 |
| original | terreno | 750 | 2.72236520 | 0.15028132 | 8776.89895306 | n/a | 0 |
| original | terreno | 1000 | 2.88033124 | 0.17303642 | 8636.45920379 | n/a | 0 |
| original | terreno | 1500 | 3.43042515 | 0.56846023 | 9384.83327463 | n/a | 0 |

## Critério de desempenho e qualidade

O limite de 5% é um critério de custo, não uma reprovação automática. Até 5% indica custo compatível. Acima de 5%, a extensão precisa ser justificada por ganho ou diferença geométrica relevante, especialmente em dados reais.

| Variante | Cenário | Passos | Overhead vs original | Variação da sinuosidade | Variação do deslocamento | Classificação |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| modificado_litologico | avulsao | 500 | 0.76% | -0.00% | -0.00% | dentro do limite de 5% |
| modificado_litologico | avulsao | 750 | 0.05% | 0.00% | -0.00% | dentro do limite de 5% |
| modificado_litologico | avulsao | 1000 | -0.93% | 2.85% | 2.60% | dentro do limite de 5% |
| modificado_litologico | avulsao | 1500 | -0.39% | -12.07% | -20.12% | dentro do limite de 5% |
| modificado_litologico | litologia_plana | 500 | -12.52% | 14.49% | -2.41% | dentro do limite de 5% |
| modificado_litologico | litologia_plana | 750 | -5.71% | -11.40% | -20.18% | dentro do limite de 5% |
| modificado_litologico | litologia_plana | 1000 | -5.82% | -3.30% | -5.46% | dentro do limite de 5% |
| modificado_litologico | litologia_plana | 1500 | -12.19% | -6.07% | -4.85% | dentro do limite de 5% |
| modificado_litologico | plano | 500 | 1.57% | -0.00% | -0.00% | dentro do limite de 5% |
| modificado_litologico | plano | 750 | 1.44% | 0.00% | 0.01% | dentro do limite de 5% |
| modificado_litologico | plano | 1000 | 4.42% | 3.41% | 10.41% | dentro do limite de 5% |
| modificado_litologico | plano | 1500 | -1.58% | -7.10% | -7.88% | dentro do limite de 5% |
| modificado_litologico | relevo_litologia | 500 | 33.24% | 19.09% | 10.99% | justificar com ganho de qualidade |
| modificado_litologico | relevo_litologia | 750 | 18.87% | 1.88% | -13.98% | justificar com ganho de qualidade |
| modificado_litologico | relevo_litologia | 1000 | 15.29% | -1.40% | -6.93% | justificar com ganho de qualidade |
| modificado_litologico | relevo_litologia | 1500 | 9.88% | 3.38% | 9.37% | justificar com ganho de qualidade |
| modificado_litologico | rio_real | 500 | 12.89% | 0.42% | 8.65% | justificar com ganho de qualidade |
| modificado_litologico | rio_real | 750 | 7.95% | -6.70% | 1.04% | justificar com ganho de qualidade |
| modificado_litologico | rio_real | 1000 | 7.23% | -0.67% | -0.54% | justificar com ganho de qualidade |
| modificado_litologico | rio_real | 1500 | 8.69% | 6.94% | 2.09% | justificar com ganho de qualidade |
| modificado_litologico | terreno | 500 | 44.73% | 4.59% | -5.23% | justificar com ganho de qualidade |
| modificado_litologico | terreno | 750 | 33.59% | -11.61% | -18.32% | justificar com ganho de qualidade |
| modificado_litologico | terreno | 1000 | 22.00% | -13.83% | -15.28% | justificar com ganho de qualidade |
| modificado_litologico | terreno | 1500 | 5.11% | -19.20% | -20.58% | justificar com ganho de qualidade |
| modificado_neutro | avulsao | 500 | -0.26% | -0.00% | -0.00% | dentro do limite de 5% |
| modificado_neutro | avulsao | 750 | 0.93% | 0.00% | -0.00% | dentro do limite de 5% |
| modificado_neutro | avulsao | 1000 | -0.12% | -1.12% | 0.23% | dentro do limite de 5% |
| modificado_neutro | avulsao | 1500 | -3.26% | -1.82% | -6.88% | dentro do limite de 5% |
| modificado_neutro | litologia_plana | 500 | -20.93% | -0.00% | -0.00% | dentro do limite de 5% |
| modificado_neutro | litologia_plana | 750 | -8.71% | 0.00% | 0.01% | dentro do limite de 5% |
| modificado_neutro | litologia_plana | 1000 | 0.93% | -9.10% | -3.87% | dentro do limite de 5% |
| modificado_neutro | litologia_plana | 1500 | -5.68% | -5.64% | -2.34% | dentro do limite de 5% |
| modificado_neutro | plano | 500 | 2.51% | -0.00% | -0.00% | dentro do limite de 5% |
| modificado_neutro | plano | 750 | 0.54% | 0.00% | 0.01% | dentro do limite de 5% |
| modificado_neutro | plano | 1000 | 1.19% | -9.10% | -3.87% | dentro do limite de 5% |
| modificado_neutro | plano | 1500 | -6.29% | -5.64% | -2.34% | dentro do limite de 5% |
| modificado_neutro | relevo_litologia | 500 | 4.12% | 0.00% | -0.00% | dentro do limite de 5% |
| modificado_neutro | relevo_litologia | 750 | -1.22% | 0.00% | 0.00% | dentro do limite de 5% |
| modificado_neutro | relevo_litologia | 1000 | -1.53% | -0.44% | 0.04% | dentro do limite de 5% |
| modificado_neutro | relevo_litologia | 1500 | -0.23% | 7.22% | -3.28% | dentro do limite de 5% |
| modificado_neutro | rio_real | 500 | 0.38% | -0.00% | -0.00% | dentro do limite de 5% |
| modificado_neutro | rio_real | 750 | 0.06% | -0.23% | -0.60% | dentro do limite de 5% |
| modificado_neutro | rio_real | 1000 | -0.88% | 2.60% | -0.03% | dentro do limite de 5% |
| modificado_neutro | rio_real | 1500 | -0.08% | 0.86% | 0.52% | dentro do limite de 5% |
| modificado_neutro | terreno | 500 | -2.67% | -0.00% | 0.00% | dentro do limite de 5% |
| modificado_neutro | terreno | 750 | 1.37% | 0.00% | 0.00% | dentro do limite de 5% |
| modificado_neutro | terreno | 1000 | 0.43% | 0.35% | -1.27% | dentro do limite de 5% |
| modificado_neutro | terreno | 1500 | 7.25% | -4.11% | -0.66% | justificar com ganho de qualidade |
| original | avulsao | 500 | 0.00% | 0.00% | 0.00% | baseline |
| original | avulsao | 750 | 0.00% | 0.00% | 0.00% | baseline |
| original | avulsao | 1000 | 0.00% | 0.00% | 0.00% | baseline |
| original | avulsao | 1500 | 0.00% | 0.00% | 0.00% | baseline |
| original | litologia_plana | 500 | 0.00% | 0.00% | 0.00% | baseline |
| original | litologia_plana | 750 | 0.00% | 0.00% | 0.00% | baseline |
| original | litologia_plana | 1000 | 0.00% | 0.00% | 0.00% | baseline |
| original | litologia_plana | 1500 | 0.00% | 0.00% | 0.00% | baseline |
| original | plano | 500 | 0.00% | 0.00% | 0.00% | baseline |
| original | plano | 750 | 0.00% | 0.00% | 0.00% | baseline |
| original | plano | 1000 | 0.00% | 0.00% | 0.00% | baseline |
| original | plano | 1500 | 0.00% | 0.00% | 0.00% | baseline |
| original | relevo_litologia | 500 | 0.00% | 0.00% | 0.00% | baseline |
| original | relevo_litologia | 750 | 0.00% | 0.00% | 0.00% | baseline |
| original | relevo_litologia | 1000 | 0.00% | 0.00% | 0.00% | baseline |
| original | relevo_litologia | 1500 | 0.00% | 0.00% | 0.00% | baseline |
| original | rio_real | 500 | 0.00% | 0.00% | 0.00% | baseline |
| original | rio_real | 750 | 0.00% | 0.00% | 0.00% | baseline |
| original | rio_real | 1000 | 0.00% | 0.00% | 0.00% | baseline |
| original | rio_real | 1500 | 0.00% | 0.00% | 0.00% | baseline |
| original | terreno | 500 | 0.00% | 0.00% | 0.00% | baseline |
| original | terreno | 750 | 0.00% | 0.00% | 0.00% | baseline |
| original | terreno | 1000 | 0.00% | 0.00% | 0.00% | baseline |
| original | terreno | 1500 | 0.00% | 0.00% | 0.00% | baseline |

## Interpretação

- `modificado_neutro` mede o custo estrutural da extensão quando `E=1`.
- `modificado_litologico` mede o custo adicional das consultas e da modulação espacial.
- O overhead é calculado pela mediana em relação à variante `original` do mesmo cenário.
- O overhead contra `modificado_neutro` isola o custo da litologia.
- Diferenças geométricas não são automaticamente melhorias; em dados reais devem ser comparadas ao traçado ou relevo de referência.
- Os CSVs bruto e resumido permitem reproduzir as tabelas sem executar novamente o benchmark.
