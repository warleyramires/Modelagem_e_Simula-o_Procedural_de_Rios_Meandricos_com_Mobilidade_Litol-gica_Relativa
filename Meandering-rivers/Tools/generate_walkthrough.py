#!/usr/bin/env python3
"""Gera o HTML interativo autocontido da execução real."""
from __future__ import annotations

import base64
import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PROJECT = ROOT / "Meandering-rivers"
DATA = PROJECT / "Resources" / "real_river"
BUILD = Path("/tmp/rio_sao_francisco_walkthrough")
JSON_OUTPUT = BUILD.with_suffix(".json")
HTML_OUTPUT = ROOT / "rio_sao_francisco_walkthrough.html"


def image_data(path: Path) -> str:
    return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def run_exporter() -> None:
    command = [
        "g++", "-std=c++17", "-O2", "-ICode/Include",
        "Tools/real_river_walkthrough.cpp",
        "Code/Source/cubic-curve-set.cpp", "Code/Source/cubic-curve.cpp",
        "Code/Source/cubic.cpp", "Code/Source/linear.cpp",
        "Code/Source/meanders-channel.cpp", "Code/Source/meanders-simulation.cpp",
        "Code/Source/quadric.cpp", "-o", str(BUILD),
    ]
    subprocess.run(command, cwd=PROJECT, check=True)
    subprocess.run([str(BUILD), str(DATA), str(JSON_OUTPUT)], cwd=PROJECT, check=True)


def make_html(payload: dict) -> str:
    manifest = (DATA / "manifest.json").read_text(encoding="utf-8")
    html = r"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Walkthrough — Rio São Francisco</title>
<style>
:root{--bg:#09111f;--panel:#111d31;--panel2:#172640;--text:#edf4ff;--muted:#a9bad4;--blue:#59a9ff;--orange:#ff9d4d;--green:#63ddb1;--line:#2d4568}
*{box-sizing:border-box}body{margin:0;background:radial-gradient(circle at top,#142846 0,#09111f 48%);color:var(--text);font:16px/1.5 system-ui,sans-serif}
main{max-width:1240px;margin:auto;padding:28px 22px 70px}h1{font-size:clamp(2rem,4vw,3.6rem);line-height:1.05;margin:.2em 0}h2{margin-top:0}h3{color:var(--blue)}p{color:var(--muted)}
.eyebrow{color:var(--green);font-weight:700;letter-spacing:.08em;text-transform:uppercase}.nav{display:flex;gap:8px;flex-wrap:wrap;margin:24px 0}
button{border:1px solid var(--line);border-radius:10px;background:var(--panel);color:var(--text);padding:10px 14px;cursor:pointer}button:hover,button.active{background:var(--blue);color:#06101e}
.page{display:none}.page.active{display:block}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px}.card{background:rgba(17,29,49,.9);border:1px solid var(--line);border-radius:16px;padding:18px;box-shadow:0 10px 30px #0002}
.media{width:100%;border-radius:12px;background:#fff}.formula{font-family:ui-monospace,monospace;background:#07101d;border-left:3px solid var(--green);padding:14px;border-radius:8px;overflow:auto;color:#dcecff;white-space:pre-wrap}
.tag{display:inline-block;padding:4px 8px;border-radius:999px;background:#203653;color:#cbe3ff;margin:2px}table{border-collapse:collapse;width:100%;font-size:.92rem}th,td{border-bottom:1px solid var(--line);padding:8px;text-align:right}th:first-child,td:first-child{text-align:left}
.stage{display:flex;gap:10px;flex-wrap:wrap;align-items:center}.stage span{padding:10px 12px;background:var(--panel2);border-radius:9px}.stage b{color:var(--green)}
.timeline{width:100%}canvas{display:block;width:100%;height:auto;border-radius:12px;background:#eef2f4}pre{white-space:pre-wrap;color:#c6d7ed;background:#07101d;padding:14px;border-radius:10px;max-height:280px;overflow:auto}
.legend{display:flex;gap:16px;flex-wrap:wrap;color:var(--muted);margin:8px 0}.dot{width:12px;height:12px;display:inline-block;border-radius:50%;margin-right:5px}.callout{border-left:4px solid var(--orange);padding-left:14px}code{color:#bde1ff}
</style>
</head>
<body><main>
<div class="eyebrow">Demonstração executável · dados reais</div>
<h1>Como o rio São Francisco é simulado</h1>
<p>Walkthrough interativo da implementação com mobilidade litológica relativa, desde os arquivos de entrada até os estados de 500 passos.</p>
<div class="nav" id="nav"></div>

<section id="p1" class="page active"><div class="grid">
<div class="card"><h2>Experimento reproduzido</h2><p>Trecho Juazeiro/Petrolina, carregado do pacote versionado do projeto. As duas variantes partem da mesma centerline, terreno, semente e parâmetros.</p><span class="tag">seed 1234</span><span class="tag">500 passos</span><span class="tag">6 snapshots</span><span class="tag">largura 5 m</span></div>
<div class="card"><h2>Variantes</h2><p><b style="color:var(--blue)">Neutro:</b> usa o campo uniforme E=1. <b style="color:var(--orange)">Litológico:</b> consulta o campo E na margem externa e modula a migração.</p><div class="formula">E &lt; Ē → resistente → migração menor
E = Ē → mobilidade 1 → neutro
E &gt; Ē → erodível → migração maior</div></div></div>
<div class="card" style="margin-top:16px"><h2>O que este material prova</h2><p>Ele mostra o funcionamento concreto do algoritmo sobre entradas reais e permite inspecionar a evolução geométrica. A litologia é uma proxy qualitativa; portanto, a demonstração não é, sozinha, uma prova de realismo físico.</p></div></section>

<section id="p2" class="page"><div class="grid"><div class="card"><h2>Mapa de elevação</h2><img class="media" src="__TERRAIN__" alt="Mapa de elevação usado como terreno"><p>O PNG é convertido em um <code>ScalarField2D</code> de 400×400 células no domínio de 20 km.</p></div><div class="card"><h2>Campo litológico E</h2><img class="media" src="__LITHOLOGY__" alt="Campo litológico usado na simulação"><p>Cada intensidade do PNG é convertida linearmente para E entre 0,25 e 1,75. O campo é independente do relevo.</p></div></div><div class="card" style="margin-top:16px"><h2>Metadados da entrada</h2><pre>__MANIFEST__</pre></div></section>

<section id="p3" class="page"><div class="card"><h2>Pipeline de uma iteração</h2><div class="stage"><span>1. centerline + terreno + E</span><b>→</b><span>2. curvatura e taxas</span><b>→</b><span>3. normal local</span><b>→</b><span>4. margem externa</span><b>→</b><span>5. mobilidade</span><b>→</b><span>6. migração</span><b>→</b><span>7. cutoff</span><b>→</b><span>8. reamostragem</span></div><p>A cada passo, a posição atual entra no cálculo do próximo passo. Por isso, pequenas diferenças locais podem se acumular ao longo da trajetória.</p></div><div class="grid" style="margin-top:16px"><div class="card"><h3>Terreno</h3><p>O gradiente do terreno produz o peso de declividade. Ele continua existindo nas duas variantes.</p></div><div class="card"><h3>Litologia</h3><p>Apenas a versão litológica consulta E. A versão neutra mantém o mesmo caminho estrutural, mas com E=1.</p></div><div class="card"><h3>Geometria</h3><p>Depois da migração, cutoffs podem remover arcos e a spline é reamostrada aproximadamente a cada 50 m.</p></div></div></section>

<section id="p4" class="page"><div class="card"><h2>Uma interpolação bilinear real</h2><p>O diagnóstico abaixo foi coletado de um ponto do primeiro estado da execução litológica. A consulta ocorre na margem externa, a meia largura do centroline.</p><div id="diag"></div><div class="formula" id="interpFormula"></div></div></section>

<section id="p5" class="page"><div class="card"><h2>De E até a taxa de migração</h2><div class="formula" id="mobilityFormula"></div><p>O valor consultado é dividido pela média espacial do campo. O clamp impede que um valor extremo cause um deslocamento instável em um único passo.</p></div><div class="grid" style="margin-top:16px"><div class="card"><h3>E resistente</h3><p>Quando E é menor que Ē, a razão é menor que 1 e o deslocamento lateral diminui.</p></div><div class="card"><h3>E neutro</h3><p>Quando E=Ē, a mobilidade é 1 e a taxa original não é alterada.</p></div><div class="card"><h3>E erodível</h3><p>Quando E é maior que Ē, a mobilidade aumenta até o limite 2, acelerando a migração.</p></div></div></section>

<section id="p6" class="page"><div class="card"><h2>Evolução da execução</h2><div class="legend"><span><i class="dot" style="background:var(--blue)"></i>neutro</span><span><i class="dot" style="background:var(--orange)"></i>litológico</span></div><input id="stepSlider" class="timeline" type="range" min="0" max="5" value="0"><p>Passo selecionado: <b id="stepLabel">0</b></p><canvas id="snapshotCanvas" width="900" height="560"></canvas><div id="stepMetrics"></div></div></section>

<section id="p7" class="page"><div class="card"><h2>Comparação dos estados</h2><p>Use a tabela para observar como a geometria e o número de pontos mudam. A trajetória litológica não precisa ser sempre “melhor”: ela representa uma hipótese diferente de mobilidade do substrato.</p><div id="comparison"></div></div></section>

<section id="p8" class="page"><div class="card"><h2>Como interpretar corretamente</h2><p>O campo geológico foi convertido em E por regras proxy registradas no manifesto. O resultado mostra que a extensão está operando sobre dados reais, mas não substitui calibração hidrodinâmica, séries de vazão, largura observada e validação histórica independente.</p><div class="callout"><b>Conclusão desta demonstração:</b> o algoritmo consegue carregar os insumos reais, consultar E na margem, aplicar a mobilidade e produzir uma trajetória em evolução. A qualidade física deve ser avaliada separadamente por erro contra centerlines observadas.</div></div><div class="card" style="margin-top:16px"><h2>Reprodução</h2><p>O HTML contém os resultados exportados. A execução foi feita com a mesma rotina de simulação do projeto e os arquivos em <code>Meandering-rivers/Resources/real_river</code>.</p></div></section>

<script>
const DATA=__DATA__;
const labels=["Visão geral","Entradas","Fluxo","Interpolação","Mobilidade E","Snapshots","Comparação","Limitações"];
const nav=document.getElementById("nav");
labels.forEach(function(label,i){const b=document.createElement("button");b.textContent=label;b.dataset.page="p"+(i+1);if(i===0)b.className="active";b.onclick=function(){document.querySelectorAll(".page").forEach(function(p){p.classList.remove("active")});document.getElementById(b.dataset.page).classList.add("active");document.querySelectorAll(".nav button").forEach(function(x){x.classList.remove("active")});b.classList.add("active")};nav.appendChild(b)});
const variants=Object.fromEntries(DATA.variants.map(function(v){return [v.variant,v]}));const d=variants.modificado_litologico.diagnostic;
function n(x,digits){return Number(x).toFixed(digits===undefined?3:digits)}
document.getElementById("diag").innerHTML="<table><tr><th>Item</th><th>Valor</th></tr><tr><td>Índice do ponto</td><td>"+d.point_index+"</td></tr><tr><td>Curvatura</td><td>"+n(d.curvature,8)+"</td></tr><tr><td>Normal local</td><td>("+n(d.normal[0])+", "+n(d.normal[1])+")</td></tr><tr><td>Ponto consultado na margem</td><td>("+n(d.query[0])+", "+n(d.query[1])+")</td></tr><tr><td>Ē (média espacial)</td><td>"+n(d.mean,5)+"</td></tr><tr><td>E_margem interpolado</td><td>"+n(d.value,5)+"</td></tr><tr><td>E_margem / Ē</td><td>"+n(d.ratio,5)+"</td></tr><tr><td>Mobilidade após clamp</td><td>"+n(d.mobility,5)+"</td></tr></table>";
document.getElementById("interpFormula").textContent="E = (1-u)(1-v)E₁ + (1-u)vE₂ + u(1-v)E₄ + uvE₃\nu="+n(d.local_u,5)+", v="+n(d.local_v,5)+"\nVértices [E₁, E₂, E₄, E₃] = ["+d.corners.map(function(x){return n(x,5)}).join(", ")+"]\nE_margem = "+n(d.value,5);
document.getElementById("mobilityFormula").textContent="mobilidade = clamp(E_margem / Ē, 0.25, 2.0)\n                  = clamp("+n(d.value,5)+" / "+n(d.mean,5)+", 0.25, 2.0)\n                  = "+n(d.mobility,5)+"\n\ntaxa final = taxa base × mobilidade\n           = "+n(d.base_rate,10)+" × "+n(d.mobility,5)+"\n           = "+n(d.final_rate,10);
function draw(){const index=Number(document.getElementById("stepSlider").value),canvas=document.getElementById("snapshotCanvas"),ctx=canvas.getContext("2d");ctx.clearRect(0,0,canvas.width,canvas.height);ctx.fillStyle="#f1f4f5";ctx.fillRect(0,0,canvas.width,canvas.height);const all=variants.modificado_neutro.snapshots[index].points.concat(variants.modificado_litologico.snapshots[index].points);const xs=all.map(function(p){return p[0]}),ys=all.map(function(p){return p[1]});const minX=Math.min.apply(null,xs),maxX=Math.max.apply(null,xs),minY=Math.min.apply(null,ys),maxY=Math.max.apply(null,ys),pad=48,scale=Math.min((canvas.width-2*pad)/(maxX-minX||1),(canvas.height-2*pad)/(maxY-minY||1));function line(points,color){ctx.beginPath();points.forEach(function(p,i){const x=pad+(p[0]-minX)*scale,y=canvas.height-pad-(p[1]-minY)*scale;i?ctx.lineTo(x,y):ctx.moveTo(x,y)});ctx.strokeStyle=color;ctx.lineWidth=3;ctx.stroke()}line(variants.modificado_neutro.snapshots[index].points,"#1685e5");line(variants.modificado_litologico.snapshots[index].points,"#ed7d25");document.getElementById("stepLabel").textContent=variants.modificado_neutro.snapshots[index].step;const a=variants.modificado_neutro.snapshots[index],b=variants.modificado_litologico.snapshots[index];document.getElementById("stepMetrics").innerHTML="<table><tr><th>Variante</th><th>Pontos</th><th>Sinuosidade</th><th>Comprimento curvilíneo</th><th>Deslocamento máximo</th></tr><tr><td>Neutro</td><td>"+a.point_count+"</td><td>"+n(a.sinuosity)+"</td><td>"+n(a.curvilinear_length,1)+" m</td><td>"+n(a.max_lateral_displacement,1)+" m</td></tr><tr><td>Litológico</td><td>"+b.point_count+"</td><td>"+n(b.sinuosity)+"</td><td>"+n(b.curvilinear_length,1)+" m</td><td>"+n(b.max_lateral_displacement,1)+" m</td></tr></table>"}document.getElementById("stepSlider").oninput=draw;draw();
let rows="";for(let i=0;i<variants.modificado_neutro.snapshots.length;i++){const a=variants.modificado_neutro.snapshots[i],b=variants.modificado_litologico.snapshots[i];rows+="<tr><td>"+a.step+"</td><td>"+a.point_count+"</td><td>"+b.point_count+"</td><td>"+n(a.sinuosity)+"</td><td>"+n(b.sinuosity)+"</td><td>"+n(a.max_lateral_displacement,1)+"</td><td>"+n(b.max_lateral_displacement,1)+"</td></tr>"}document.getElementById("comparison").innerHTML="<table><tr><th>Passo</th><th>Pts neutro</th><th>Pts lito</th><th>Sinuosidade neutro</th><th>Sinuosidade lito</th><th>Desloc. neutro</th><th>Desloc. lito</th></tr>"+rows+"</table>";
</script></body></html>"""
    replacements = {
        "__DATA__": json.dumps(payload, ensure_ascii=False, separators=(",", ":")),
        "__TERRAIN__": image_data(DATA / "terrain.png"),
        "__LITHOLOGY__": image_data(DATA / "lithology.png"),
        "__MANIFEST__": manifest,
    }
    for marker, value in replacements.items():
        html = html.replace(marker, value)
    return html


def main() -> None:
    run_exporter()
    payload = json.loads(JSON_OUTPUT.read_text(encoding="utf-8"))
    HTML_OUTPUT.write_text(make_html(payload), encoding="utf-8")
    print(HTML_OUTPUT)


if __name__ == "__main__":
    main()
