# Validação histórica do Rio São Francisco

A linha de 1985 foi usada como estado inicial (orientada de montante para jusante, SW para NE, assim como todas as referências); cada data posterior foi comparada com a simulação usando o mesmo terreno, litologia, sementes e número equivalente de passos. O erro é a distância simétrica ponto-segmento entre a linha simulada e a linha extraída por NDWI, restrita à faixa longitudinal de sobreposição comum para evitar artefatos de truncamento nas bordas das máscaras de água.

## Resultados

| Ano | Passos | Variante | Tempo mediano (s) | Erro médio (m) | RMSE (m) | D95 (m) | Erro máximo (m) | Variação do erro | Classificação |
|---:|---:|---|---:|---:|---:|---:|---:|---:|---|
| 1995 | 33 | modificado_litologico | 0.284 | 47.88 | 99.57 | 257.46 | 488.66 | +5.95% | comparável |
| 1995 | 33 | modificado_neutro | 0.328 | 45.18 | 98.23 | 260.84 | 483.43 | +0.00% | controle neutro |
| 1995 | 33 | original | 0.426 | 45.18 | 98.23 | 260.84 | 483.43 | +0.00% | baseline |
| 2005 | 67 | modificado_litologico | 0.634 | 56.60 | 104.39 | 251.68 | 492.53 | +16.12% | comparável |
| 2005 | 67 | modificado_neutro | 0.663 | 48.75 | 100.01 | 258.22 | 487.44 | +0.00% | controle neutro |
| 2005 | 67 | original | 0.646 | 48.75 | 100.01 | 258.22 | 487.44 | +0.00% | baseline |
| 2015 | 100 | modificado_litologico | 0.985 | 80.40 | 128.16 | 303.54 | 568.48 | +24.68% | comparável |
| 2015 | 100 | modificado_neutro | 1.186 | 64.49 | 117.71 | 292.38 | 538.01 | +0.00% | controle neutro |
| 2015 | 100 | original | 0.898 | 64.49 | 117.71 | 292.38 | 538.01 | +0.00% | baseline |
| 2020 | 117 | modificado_litologico | 2.884 | 125.21 | 163.75 | 333.87 | 529.06 | +11.30% | comparável |
| 2020 | 117 | modificado_neutro | 1.631 | 112.50 | 153.84 | 312.74 | 540.86 | +0.00% | controle neutro |
| 2020 | 117 | original | 1.066 | 112.50 | 153.84 | 312.74 | 540.86 | +0.00% | baseline |
| 2025 | 133 | modificado_litologico | 1.488 | 110.60 | 147.26 | 296.01 | 586.35 | +23.85% | comparável |
| 2025 | 133 | modificado_neutro | 1.306 | 89.30 | 129.04 | 271.52 | 508.92 | +0.00% | controle neutro |
| 2025 | 133 | original | 1.307 | 89.30 | 129.04 | 271.52 | 508.92 | +0.00% | baseline |

## Critério

A versão litológica é considerada melhor quando reduz o erro em pelo menos 5% e mais de 30 m; é comparável quando a diferença fica abaixo de um desses limites. Essa comparação mede aderência geométrica às linhas extraídas, não prova causalidade geológica absoluta.

O original não consulta o campo E. Portanto, a variante litológica é funcionalmente a única que modela resistência espacial; a classificação acima responde se essa capacidade também reduziu o erro histórico.
