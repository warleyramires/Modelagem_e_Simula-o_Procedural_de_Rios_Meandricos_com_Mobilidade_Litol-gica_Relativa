ARTIGO DE COMPUTAÇÃO GRÁFICA
IFNMG - Bacharelado em Ciência da Computação - 2026/2

FORMATO
-------
Modelo da disciplina, em duas colunas. Extensão de 8 a 12 páginas,
incluindo as referências.

ARQUIVOS
--------
artigo_cg_conferencia.tex  - arquivo principal
diagnostico_*.tex           - método, resultados e discussão dos ensaios
tabela_benchmark.tex       - tabela gerada a partir do benchmark arquivado
referencias.bib            - base bibliográfica
figures/                   - figuras vetoriais usadas no artigo
artigo_cg_conferencia.pdf  - compilação do artigo

OVERLEAF
--------
Importe Checkpoint_2/Artigo_LaTeX_Overleaf.zip e selecione XeLaTeX.

COMPILAÇÃO LOCAL
----------------
latexmk -xelatex artigo_cg_conferencia.tex

Em uma distribuição TeX sem latexmk:

xelatex artigo_cg_conferencia.tex
bibtex artigo_cg_conferencia
xelatex artigo_cg_conferencia.tex
xelatex artigo_cg_conferencia.tex
