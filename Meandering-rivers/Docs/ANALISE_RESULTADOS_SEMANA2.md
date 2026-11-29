# Análise de custo computacional, ganho geométrico e reprodutibilidade (Semana 2)

Este documento consolida a interpretação do benchmark ampliado (`ee13221`, 216 execuções com 3 sementes: `1234`, `4321` e `9999`), a validação do cenário real do Rio São Francisco (`rio_real`) e a reprodução de todos os testes em ambiente limpo (`cpp-env:latest`, `g++ 15.2.0`, `-std=c++17 -O2`).

## 1. Resumo da reprodução em ambiente limpo

Todos os executáveis foram compilados e executados sem erros (`exit code 0`) e sem valores inválidos (`NaN`/`Inf`):

| Alvo | Comando / entrada | Resultado observado |
| :--- | :--- | :--- |
| Regressão litológica | `Tests/lithology_regression.cpp` | `passed: e1, ordering, inflection, clamp, fallback, invalid, clear` |
| Regressão terreno PNG (baseline) | `Tests/resource_terrain_regression.cpp Resources/hf.png` | `passed: 100x100` |
| Regressão terreno PNG (rio real) | `Tests/resource_terrain_regression.cpp Resources/real_river/terrain.png` | `passed: 400x400` |
| Alinhamento georreferenciado | `Tests/real_river_alignment_regression.cpp` (`REAL_RIVER_DATA_DIR`) | `passed: 400x400, pts=217, elev_river=30.89 < elev_domain=301.51, E_river=1.75 > E_domain=0.71` |
| Simulador principal | `Code/Source/*.cpp` executado em `VS2022/` | Gerou `Results/meander_lithology.ppm`, `meander_terrain.ppm`, `avulsion_before.ppm` e `avulsion_after.ppm` |

## 2. Custo estrutural vs. custo litológico (critério de 5%)

### 2.1. Variante `modificado_neutro` (`E = 1`)

Em **23 de 24 combinações** (6 cenários x 4 durações), `modificado_neutro` ficou dentro do limite de 5% de overhead. No cenário `rio_real` (`400x400`, 217 vértices iniciais), o custo estrutural mediano variou entre **-0,88% e +0,38%**, mostrando que o suporte opcional ao campo litológico praticamente não acrescenta custo quando o substrato é uniforme.

### 2.2. Variante `modificado_litologico`

- **Cenários planos e avulsão (`plano`, `litologia_plana`, `avulsao`):** todas as 12 combinações ficaram **dentro do limite de 5%** (entre `-12,52%` e `+4,42%`). Em `litologia_plana` (faixas transversais em `X`), o contraste litológico já produz `+14,49%` de variação de sinuosidade em 500 passos e `-20,18%` de deslocamento lateral em 750 passos, com tempo igual ou inferior ao da baseline.
- **Cenários com relevo (`terreno`, `relevo_litologia`):** o overhead ficou acima de 5% (ex.: `+9,88%` a `+33,24%` em `relevo_litologia`; `+5,11%` a `+44,73%` em `terreno`), mas é acompanhado por alterações geométricas relevantes: em `terreno`, a sinuosidade caiu `-11,61%` (750), `-13,83%` (1000) e `-19,20%` (1500 passos), com redução de deslocamento lateral de até `-20,58%`. Parte do tempo extra decorre da maior quantidade de vértices gerados em zonas erodíveis antes dos cutoffs, e não apenas da consulta bilinear.
- **Cenário real (`rio_real`, Rio São Francisco em Juazeiro/Petrolina):** o overhead ficou estável entre **+7,23% e +12,89%**, com variação de deslocamento lateral de `+8,65%` em 500 passos e variação de sinuosidade de `-6,70%` (750 passos) e `+6,94%` (1500 passos), sempre com `0` valores inválidos.

## 3. Verificação visual e alinhamento do cenário real

- O pacote em `Resources/real_river/` (`terrain.png`, `lithology.png`, `centerline.csv` e `manifest.json`) combina o MDE Copernicus GLO-30 (30 m), o mapa geológico IBGE 1:250.000 (Folha SC24) e a hidrografia IBGE BC250 (2019) na projeção SIRGAS 2000 / UTM 24S (`EPSG:31984`).
- O teste `real_river_alignment_regression` confirmou que os 217 vértices do canal estão alinhados ao fundo do vale no MDE (`elev_river = 30,89` contra média global `301,51`) e sobre os aluviões holocênicos `N4a` do mapa geológico (`E_river = 1,75` contra média global `0,71`).
- A execução do simulador principal atualizou `Results/meander_lithology.ppm` (3,8 MB) ao lado de `Results/meander_terrain.ppm` (3,8 MB) para inspeção comparativa das trajetórias.

## 4. Limitações conhecidas

1. **Sensibilidade de longo prazo em `modificado_neutro`:** em 50 passos o erro entre `E = 1` e a baseline permanece abaixo de `1e-9`, mas acima de 1000 passos pequenas diferenças de arredondamento em ponto flutuante na interpolação bilinear podem antecipar ou atrasar o passo de um cutoff, alterando a sinuosidade final (ex.: `-9,10%` nos cenários planos em 1000 passos).
2. **Calibração física da litologia:** os valores de `E` em `Resources/real_river/manifest.json` representam uma proxy qualitativa baseada no grau de consolidação das unidades do IBGE (aluviões holocênicos vs. embasamento cristalino), não medidas diretas de erodibilidade em campo.
3. **Ausência de `reference_centerline.csv` histórico:** sem duas linhas de centro observadas em datas distintas, o experimento `rio_real` mede custo computacional, estabilidade numérica e sensibilidade geométrica entre os algoritmos, sem validar a evolução histórica exata do canal.
