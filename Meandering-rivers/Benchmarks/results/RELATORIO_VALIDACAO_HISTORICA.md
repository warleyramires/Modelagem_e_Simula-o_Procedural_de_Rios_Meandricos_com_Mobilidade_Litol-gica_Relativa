# Validação histórica do Rio São Francisco

A linha de 1985 foi usada como estado inicial; cada data posterior foi comparada com a simulação usando o mesmo terreno, litologia, sementes e número equivalente de passos. O erro é a distância média entre pontos correspondentes da linha simulada e da linha extraída por NDWI.

## Resultados

| Ano | Passos | Variante | Tempo mediano (s) | Erro médio (m) | RMSE (m) | Erro máximo (m) | Variação do erro | Classificação |
|---:|---:|---|---:|---:|---:|---:|---:|---|
| 1995 | 33 | modificado_litologico | 0.180 | 7415.36 | 7456.79 | 9021.83 | -0.32% | comparável |
| 1995 | 33 | modificado_neutro | 0.182 | 7438.91 | 7481.53 | 9013.45 | +0.00% | controle neutro |
| 1995 | 33 | original | 0.179 | 7438.91 | 7481.53 | 9013.45 | +0.00% | baseline |
| 2005 | 67 | modificado_litologico | 0.376 | 21720.83 | 24928.73 | 42228.15 | -0.57% | comparável |
| 2005 | 67 | modificado_neutro | 0.369 | 21844.82 | 25065.44 | 42228.15 | +0.00% | controle neutro |
| 2005 | 67 | original | 0.367 | 21844.82 | 25065.44 | 42228.15 | +0.00% | baseline |
| 2015 | 100 | modificado_litologico | 0.603 | 22782.74 | 26213.99 | 46490.21 | -1.42% | comparável |
| 2015 | 100 | modificado_neutro | 0.574 | 23111.72 | 26572.81 | 46490.21 | +0.00% | controle neutro |
| 2015 | 100 | original | 0.565 | 23111.72 | 26572.81 | 46490.21 | +0.00% | baseline |
| 2020 | 117 | modificado_litologico | 0.721 | 19453.16 | 23222.15 | 46307.25 | -2.53% | comparável |
| 2020 | 117 | modificado_neutro | 0.657 | 19958.88 | 23726.00 | 46307.25 | +0.00% | controle neutro |
| 2020 | 117 | original | 0.639 | 19958.88 | 23726.00 | 46307.25 | +0.00% | baseline |
| 2025 | 133 | modificado_litologico | 0.844 | 2583.84 | 3312.15 | 6484.49 | +0.14% | comparável |
| 2025 | 133 | modificado_neutro | 0.736 | 2580.23 | 3034.52 | 5496.20 | +0.00% | controle neutro |
| 2025 | 133 | original | 0.727 | 2580.23 | 3034.52 | 5496.20 | +0.00% | baseline |

## Critério

A versão litológica é considerada melhor quando reduz o erro em pelo menos 5% e mais de 30 m; é comparável quando a diferença fica abaixo de um desses limites. Essa comparação mede aderência geométrica às linhas extraídas, não prova causalidade geológica absoluta.

O original não consulta o campo E. Portanto, a variante litológica é funcionalmente a única que modela resistência espacial; a classificação acima responde se essa capacidade também reduziu o erro histórico.
