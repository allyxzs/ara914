"""Microscópio de latão sobre a lâmina da decisão (HTML inline, sem CDN)."""

PAGINA = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 914 — Interpretabilidade</title>
<style>
*{box-sizing:border-box}
body{margin:0;font-family:Georgia,'Times New Roman',serif;color:#2e2a1e;
 background:radial-gradient(ellipse at 50% 18%,#f4eedd 0,#e6dcc0 55%,#d3c49c 100%);min-height:100vh}
.bancada{max-width:1020px;margin:0 auto;padding:24px 16px 42px}
.placa{text-align:center}
.placa h1{margin:0;font-size:29px;letter-spacing:2px;text-transform:uppercase}
.placa p{margin:6px 0 0;font-style:italic;color:#6d6244}
.aviso{max-width:820px;margin:15px auto 0;text-align:center;font-size:13.5px;line-height:1.55;
 border:1px solid #a98d55;background:rgba(255,250,235,.7);padding:9px 14px;border-radius:3px}
.microscopio{display:grid;grid-template-columns:380px 1fr;gap:28px;margin-top:24px;align-items:start}
@media(max-width:820px){.microscopio{grid-template-columns:1fr}}
.instrumento{position:relative;height:470px}
.tubo{position:absolute;left:118px;top:0;width:54px;height:190px;transform:rotate(16deg);
 transform-origin:bottom center;border-radius:10px;
 background:linear-gradient(90deg,#8a6a2f,#e3c26e 45%,#8a6a2f);border:2px solid #6d5320;z-index:3}
.ocular{position:absolute;left:88px;top:-6px;width:74px;height:34px;transform:rotate(16deg);
 border-radius:8px;background:linear-gradient(180deg,#3a3428,#191611);z-index:4}
.objetiva{position:absolute;left:150px;top:168px;width:40px;height:52px;z-index:3;
 background:linear-gradient(90deg,#6d5320,#d9b45c 50%,#6d5320);
 clip-path:polygon(12% 0,88% 0,68% 100%,32% 100%)}
.braco{position:absolute;left:196px;top:60px;width:26px;height:250px;border-radius:12px;
 background:linear-gradient(90deg,#7a5c26,#c9a13b 50%,#7a5c26);border:2px solid #6d5320}
.botao-foco{position:absolute;left:222px;top:120px;width:58px;height:58px;border-radius:50%;
 background:radial-gradient(circle at 38% 32%,#f2d98c,#a87f2e 72%);border:3px solid #6d5320;
 box-shadow:0 5px 12px rgba(46,42,30,.4);transition:transform .6s}
.botao-foco::after{content:"foco";position:absolute;inset:0;display:flex;align-items:center;
 justify-content:center;font-size:11px;letter-spacing:1px;color:#4a3a14}
.mesa{position:absolute;left:36px;top:238px;width:300px;height:26px;border-radius:5px;
 background:linear-gradient(180deg,#4a4436,#2c2820);box-shadow:0 8px 16px rgba(46,42,30,.4);z-index:2}
.lamina{position:absolute;left:96px;top:226px;width:180px;height:16px;border-radius:3px;z-index:3;
 background:linear-gradient(90deg,rgba(190,220,230,.75),rgba(230,245,248,.95),rgba(190,220,230,.75));
 border:1px solid #8fb3bd}
.lamina i{position:absolute;left:50%;top:50%;width:34px;height:10px;transform:translate(-50%,-50%);
 border-radius:50%;background:rgba(176,58,46,.55)}
.base{position:absolute;left:56px;bottom:0;width:280px;height:44px;border-radius:8px 8px 14px 14px;
 background:linear-gradient(180deg,#8a6a2f,#5d4718);border:2px solid #6d5320;
 box-shadow:0 12px 22px rgba(46,42,30,.4)}
.espelho{position:absolute;left:150px;top:300px;width:64px;height:64px;border-radius:50%;
 background:radial-gradient(circle at 36% 30%,#fdfdf4,#b9c4c9 70%);border:4px solid #8a6a2f}
.lente{position:absolute;left:36px;top:238px;width:300px;height:0}
.campo{margin:0 auto;width:300px;height:300px;border-radius:50%;position:relative;overflow:hidden;
 background:radial-gradient(circle,#fdf6dd 0 62%,#e8d9ae 88%,#cbb87f 100%);
 border:10px solid #6d5320;box-shadow:inset 0 0 42px rgba(109,83,32,.45),0 14px 28px rgba(46,42,30,.35);
 display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:34px}
.campo .previsao{font-size:52px;font-weight:bold;line-height:1;color:#4a3a14}
.campo .rotulo{font-size:13px;letter-spacing:2px;text-transform:uppercase;color:#6d6244;margin-top:6px}
.campo .base-media{font-size:13.5px;font-style:italic;color:#6d6244;margin-top:10px;line-height:1.5}
.folha{background:#fffaf0;border:1px solid #c9ae72;border-radius:3px;padding:17px 19px;
 box-shadow:0 4px 12px rgba(46,42,30,.18);margin-bottom:18px}
.folha h2{margin:0 0 11px;font-size:16px;letter-spacing:1px;text-transform:uppercase}
label{display:flex;justify-content:space-between;align-items:center;gap:12px;font-size:14.5px;margin:9px 0}
input[type=range]{flex:1;accent-color:#8a6a2f}
button{font-family:inherit;cursor:pointer;background:#6d5320;color:#f7ecd2;border:1px solid #4a3a14;
 border-radius:3px;padding:9px 16px;font-size:14.5px;margin-top:8px}
button:hover{background:#85662a}
.barra{display:grid;grid-template-columns:130px 1fr 74px;gap:10px;align-items:center;
 font-size:13.5px;margin:8px 0}
.trilho{height:17px;background:#eadfc2;border:1px solid #c9ae72;position:relative}
.trilho i{position:absolute;top:0;bottom:0}
#trilha{white-space:pre-wrap;font-size:13.5px;line-height:1.7}
.rodape{text-align:center;color:#6d6244;font-style:italic;font-size:13.5px;margin-top:8px;line-height:1.6}
</style></head><body>
<div class="bancada">
 <div class="placa"><h1>🔬 Interpretabilidade</h1>
 <p>ARA 914 · microscópio de latão sobre a lâmina da decisão · local, em 127.0.0.1:9140</p></div>
 <p class="aviso"><b>Modelo de brinquedo rotulado:</b> dados sintéticos de fórmula conhecida
 (renda, anos de emprego, dívida, idade → pontuação inventada). Serve para enxergar
 <i>como</i> um modelo simples decide — não prevê nada do mundo real nem deve decidir sobre pessoas.</p>

 <div class="microscopio">
  <div>
   <div class="instrumento">
    <div class="ocular"></div><div class="tubo"></div><div class="objetiva"></div>
    <div class="braco"></div><div class="botao-foco" id="foco"></div>
    <div class="lamina"><i></i></div><div class="mesa"></div>
    <div class="espelho"></div><div class="base"></div>
   </div>
   <div class="campo">
    <div class="previsao" id="previsao">–</div>
    <div class="rotulo" id="rotulo">pontuação da lâmina</div>
    <div class="base-media" id="base-media">ajuste os atributos e examine</div>
   </div>
  </div>
  <div>
   <section class="folha"><h2>Preparar a lâmina (atributos)</h2>
    <div id="controles"></div>
    <button id="examinar">Examinar no microscópio</button>
   </section>
   <section class="folha"><h2>Contribuição de cada atributo</h2>
    <div id="contribuicoes">—</div>
    <p style="font-size:13px;color:#6d6244;line-height:1.55">Contribuição = coeficiente ×
    (valor − média do treino). Base da pessoa média + contribuições = previsão, sem sobra.</p>
   </section>
   <section class="folha"><h2>Trilha da árvore de decisão</h2><div id="trilha">—</div></section>
   <section class="folha"><h2>Importância global (permutação)</h2><div id="importancia">—</div>
    <p style="font-size:13px;color:#6d6244;line-height:1.55">Queda média do R² ao embaralhar
    cada atributo no conjunto de teste (seed fixa).</p></section>
  </div>
 </div>
 <p class="rodape" id="metricas"></p>
</div>
<script>
const ATRIBUTOS=[["renda_mensal_k","renda mensal (mil R$)",1.5,15,9,0.5],
 ["anos_emprego","anos de emprego",0,20,6,0.5],
 ["divida_ratio","dívida / renda",0,0.9,0.25,0.05],
 ["idade","idade",21,65,38,1]];
const $=id=>document.getElementById(id);
let giro=0;
for(const[nome,rotulo,min,max,valor,passo]of ATRIBUTOS){
 const l=document.createElement("label");
 l.innerHTML="<span>"+rotulo+"</span>";
 const s=document.createElement("input");s.type="range";s.id="atr-"+nome;
 s.min=min;s.max=max;s.step=passo;s.value=valor;
 const v=document.createElement("b");v.textContent=valor;
 s.oninput=()=>{v.textContent=s.value;examinar();};
 l.append(s,v);$("controles").append(l);
}
function barras(el,valores,escala,formato){
 el.innerHTML=Object.entries(valores).map(([nome,valor])=>{
  const pct=Math.min(50,Math.abs(valor)/escala*50);
  const cor=valor>=0?"#2e7d4f":"#b03a2e";
  const estilo=valor>=0?"left:50%;width:"+pct+"%":"right:50%;width:"+pct+"%";
  return "<div class=barra><span>"+nome+"</span><div class=trilho>"+
   "<i style='"+estilo+";background:"+cor+"'></i></div><b>"+formato(valor)+"</b></div>";
 }).join("");
}
async function examinar(){
 const atributos={};
 for(const[nome]of ATRIBUTOS)atributos[nome]=+$("atr-"+nome).value;
 const r=await fetch("/api/explicar",{method:"POST",
  headers:{"Content-Type":"application/json"},body:JSON.stringify({atributos})});
 const d=await r.json();const e=d.explicacao_local;
 giro+=90;$("foco").style.transform="rotate("+giro+"deg)";
 $("previsao").textContent=e.previsao.toFixed(1);
 $("rotulo").textContent=e.aprovado_brinquedo?"aprovado (brinquedo)":"não aprovado (brinquedo)";
 $("base-media").textContent="base da pessoa média: "+e.base_media.toFixed(1)+
  " · limiar do brinquedo: "+e.limiar;
 barras($("contribuicoes"),e.contribuicoes,16,v=>(v>0?"+":"")+v.toFixed(1));
 $("trilha").textContent=d.arvore_trilha.join("\\n");
}
$("examinar").onclick=examinar;
fetch("/api/demo").then(r=>r.json()).then(d=>{
 barras($("importancia"),d.importancia_permutacao,1.6,v=>v.toFixed(3));
 $("metricas").textContent="240 amostras sintéticas (180 treino / 60 teste) · R² no teste "+
  d.r2_teste.toFixed(4)+" · acurácia da árvore "+(d.acuracia_arvore_teste*100).toFixed(1)+
  "% · coeficientes recuperados ≈ fórmula verdadeira, como deve ser num brinquedo honesto.";
 examinar();
});
</script></body></html>
"""
