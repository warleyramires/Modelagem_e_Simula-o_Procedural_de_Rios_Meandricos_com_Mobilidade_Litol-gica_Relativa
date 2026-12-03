# Benchmark comparativo

Este pacote compara a baseline original do artigo com a implementação da
equipe de Warley Ramires, Alberto Henrique e Pedro Henrique Braga.

## Variantes

- `original`: código importado no commit `c86c93a`.
- `modificado_neutro`: código atual com campo litológico uniforme `E=1`.
- `modificado_litologico`: código atual com campo heterogêneo contendo zonas
  resistentes (`E=0.25`) e erodíveis (`E=1.75`).

## Cenários e iterações

- `plano`: terreno plano com faixas litológicas laterais ao canal (corredor neutro central em `|y| <= 3000`).
- `litologia_plana`: terreno plano com faixas litológicas transversais ao canal horizontal (`x < -3000` resistente, `x > 3000` erodível), eliminando redundância com `plano`.
- `terreno`: relevo sintético.
- `relevo_litologia`: relevo ondulado com campo litológico heterogêneo.
- `avulsao`: duas avulsões em 70% da simulação.
- `rio_real`: pacote externo com `terrain.png`, `lithology.png` e `centerline.csv`.

Cada cenário é executado com 500, 750, 1000 e 1500 passos. `plano` e
`litologia_plana` são controles isolados; `relevo_litologia` cobre a interação
entre relevo e litologia. A quantidade de passos aparece explicitamente nos
CSVs para impedir comparações entre execuções de durações diferentes.

O cenário `rio_real` só é incluído quando `REAL_RIVER_DATA_DIR` aponta para um
pacote preparado em `Resources/real_river` ou em outro diretório compatível.
No caso Remanso–Sobradinho, o benchmark usa largura `5.0` no domínio
normalizado para não transformar aproximações cartográficas do traçado em
cutoffs artificiais. A largura é idêntica na baseline e nas variantes
modificadas.

O número de repetições é controlado por `BENCHMARK_REPETITIONS`; os resultados
versionados informam a quantidade efetivamente executada. As sementes `1234`,
`4321` e `9999` são distribuídas ciclicamente entre as repetições. A geometria inicial,
o número de passos e os parâmetros de simulação são mantidos iguais.

## Medição

O tempo é medido com `std::chrono::steady_clock` somente durante a execução
dos passos da simulação. Compilação, inicialização dos campos e gravação de
imagens ficam fora da região cronometrada.

São coletados:

- tempo total e tempo por passo;
- sinuosidade final;
- comprimento curvilíneo e comprimento linear;
- deslocamento lateral máximo;
- quantidade final de pontos;
- ocorrência de valores inválidos.

O relatório também classifica o custo: até 5% é considerado compatível; acima
de 5%, o custo precisa ser justificado por uma melhoria ou diferença geométrica
relevante. Essa classificação não reprova automaticamente o cenário, pois a
extensão pode ser mais lenta e ainda produzir um resultado mais realista.

## Execução

```sh
./Benchmarks/run_benchmark.sh
```

Para incluir o rio real:

```sh
REAL_RIVER_DATA_DIR="$PWD/Resources/real_river" \
  BENCHMARK_REPETITIONS=3 ./Benchmarks/run_benchmark.sh
```

Os resultados são gerados em `Benchmarks/results/`:

- `benchmark_raw.csv`: uma linha por execução;
- `benchmark_summary.csv`: estatísticas agregadas;
- `RELATORIO_BENCHMARK.md`: análise comparativa.

Os executáveis também aceitam uma duração explícita:

```sh
./benchmark_original terreno 1000 10
./benchmark_modificado modificado_litologico terreno 1000 10
```

O relatório separa o overhead estrutural (`modificado_neutro`), o custo da
consulta litológica (`modificado_litologico` contra `modificado_neutro`) e o
efeito total em relação à baseline.

## Validação histórica

Os resultados históricos ficam separados do benchmark sintético em:

- `results/historical_raw.csv`;
- `results/historical_summary.csv`;
- `results/RELATORIO_VALIDACAO_HISTORICA.md`.

As linhas de 1985, 1995, 2005, 2015, 2020 e 2025 são extraídas de imagens
Landsat por NDWI e orientadas no sentido real de escoamento (SW para NE). A
simulação começa na linha de 1985 e usa passos equivalentes ao intervalo de anos
até cada referência. O erro geométrico usa distância simétrica ponto-segmento na
faixa longitudinal de sobreposição comum (`reference_centerline_error`,
`reference_centerline_rmse`, `reference_centerline_p95` e
`reference_centerline_max_error`), evitando artefatos de truncamento nas bordas
das máscaras NDWI.
