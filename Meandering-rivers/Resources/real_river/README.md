# Pacote de rio real

## Caso versionado: Remanso–Sobradinho

O pacote de referência é preparado a partir do trecho do Rio São Francisco
presente no arquivo `SIG (Vetores) - Mapa Geológico: ARIM Remanso-Sobradinho`
do GeoSGB. A linha hidrográfica e a litologia são provenientes do mesmo
recorte regional; o relevo é o DEM HydroSHEDS 15s para a América do Sul,
porque as coleções MDE do IBGE disponíveis não cobrem essa região.

Os arquivos brutos ficam em `raw/` e são ignorados pelo Git. Os arquivos
processados pequenos podem ser versionados para que o benchmark seja
reproduzível sem repetir o download.

Preparação reproduzível:

```sh
python3 Tools/build_lithology_mapping.py \
  Resources/real_river/remanso_sobradinho/intermediate/Remanso_Sobradinho/Litologia/remanso_sobradinho_lito.shp \
  Resources/real_river/remanso_sobradinho/lithology_mapping.csv

python3 Tools/prepare_real_river.py \
  Resources/real_river/remanso_sobradinho/intermediate/hyd_sa_dem_15s.tif \
  Resources/real_river/remanso_sobradinho/intermediate/Remanso_Sobradinho/Hidrografia/remanso_sobradinho_drenagem_unifilar_l.shp \
  Resources/real_river/remanso_sobradinho/intermediate/Remanso_Sobradinho/Litologia/remanso_sobradinho_lito.shp \
  Resources/real_river/remanso_sobradinho/lithology_mapping.csv \
  Resources/real_river/remanso_sobradinho \
  --river-name "Rio São Francisco" \
  --geology-field COD_UNI_ES \
  --start-fraction 0.35 \
  --end-fraction 0.55
```

O caso usa as frações 0,35–0,55 da maior geometria contínua para evitar que
uma volta fechada do traçado cartográfico seja interpretada pelo algoritmo de
cutoff como uma aproximação artificial. As três variantes continuam usando o
mesmo trecho e a mesma largura de canal (`5.0`) no benchmark real.

O comando requer as dependências listadas em
[`Tools/requirements-real-river.txt`](../../Tools/requirements-real-river.txt).

Este diretório recebe o pacote gerado por `Tools/prepare_real_river.sh`.
Arquivos esperados:

```text
terrain.png
lithology.png
centerline.csv
reference_centerline.csv (opcional)
manifest.json
```

O pacote não deve ser preenchido com um PNG sem procedência. Para o primeiro
experimento, use um trecho meandrante do Rio São Francisco:

- rede hidrográfica: ANA/SNIRH;
- elevação: MDE do IBGE;
- litologia: mapa geológico do SGB/GeoSGB.

O `manifest.json` deve registrar a fonte, a data, o sistema de coordenadas, a
resolução, a extensão e as regras usadas para converter litologia em `E`.

Depois de preparar o pacote, execute os benchmarks assim:

```sh
REAL_RIVER_DATA_DIR="$PWD/Resources/real_river" \
  BENCHMARK_REPETITIONS=3 ./Benchmarks/run_benchmark.sh
```

O benchmark executará o cenário `rio_real` na baseline original e nas duas
variantes modificadas usando os mesmos arquivos e pontos iniciais.

Se `reference_centerline.csv` existir, ele será tratado como o traçado
observado de referência no fim do intervalo. O relatório calculará o erro
médio entre o canal simulado e esse traçado. Sem esse arquivo, o benchmark
continua válido para comparar custo e divergência entre os algoritmos, mas não
afirma que a trajetória final reproduziu a evolução histórica do rio.
