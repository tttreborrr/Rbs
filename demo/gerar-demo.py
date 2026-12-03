#!/usr/bin/env python3
"""Gera demo/painel-chuva-demo.html: o painel com fazendas e planilhas INVENTADAS, para ver como fica.
Nada aqui é dado real. Os dados ficam guardados num espaço separado do navegador (não mistura com o painel de verdade)."""
import json, random, os
AQUI = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(AQUI, '..', 'painel-chuva.html'), encoding='utf-8').read()
random.seed(7)
NOMES = {"NOR": ["Água Limpa", "Bela Vista", "Cabeceira", "Capão Alto", "Esperança"],
         "SUL": ["Jatobá", "Lagoa Seca", "Mangueiral", "Recanto"],
         "LES": ["Sucupira", "Vereda", "Pau-Brasil"]}
CENTRO = {"NOR": (-20.70, -52.78), "SUL": (-20.86, -52.70), "LES": (-20.76, -52.56)}
def dms(v, pos, neg):
    h = neg if v < 0 else pos; v = abs(v); g = int(v); m = int((v - g) * 60); s = (v - g - m / 60) * 3600
    return f"{g}°{m:02d}'{s:05.2f}\"{h}"
faz, linhas, idn = [], ["id\tfazenda\tCoordenadas\tFrente"], 9101
for fr, nomes in NOMES.items():
    for n in nomes:
        la = round(CENTRO[fr][0] + random.uniform(-.045, .045), 5); lo = round(CENTRO[fr][1] + random.uniform(-.05, .05), 5)
        faz.append([idn, n, fr, la, lo]); linhas.append(f"{idn}\t{n} - {fr}\t{dms(la,'N','S')} {dms(lo,'E','W')}\t{fr}"); idn += 1
cfg = {"stamp": "demo-1", "text": "\n".join(linhas), "params": None, "logo": ""}
s = src
def rep(a, b):
    global s
    assert a in s, a[:60]; s = s.replace(a, b)
rep('<script type="application/json" id="painel-config">{"stamp":"","text":null,"params":null,"logo":""}</script>',
    '<script type="application/json" id="painel-config">' + json.dumps(cfg, ensure_ascii=False).replace('</', '<\\/') + '</script>')
# espaço de memória separado do painel de verdade
s = s.replace('"chuvaFazendas.v1"', '"chuvaFazendasDemo.v1"').replace('indexedDB.open("chuvaFazendas", 1)', 'indexedDB.open("chuvaFazendasDemo", 1)').replace('indexedDB.deleteDatabase("chuvaFazendas")', 'indexedDB.deleteDatabase("chuvaFazendasDemo")')
# chuva de exemplo ao abrir (Atualizar busca a previsão real para esses pontos inventados)
rep('state.wantDemo = /[?&]demo/.test(location.search);', 'state.wantDemo = true;')
rep('</title>', ' (demonstração)</title>')
faixa = ('<div style="background:#f2c230;color:#12201a;font:600 13px/1.3 var(--font-body);padding:8px 16px;text-align:center">'
         'Demonstração com fazendas e planilhas inventadas. Nada aqui é dado real da empresa. '
         '<button type="button" id="demoReset" style="margin-left:8px;font:inherit;border:1px solid #12201a;background:none;border-radius:6px;padding:2px 10px;cursor:pointer">Recomeçar a demonstração</button></div>')
i = s.index('<body'); i = s.index('>', i) + 1; s = s[:i] + faixa + s[i:]
GER = r'''<script>
/* Demonstração: monta planilhas e shapes inventados e carrega pelos mesmos botões que o usuário usaria. */
(function () {
  var FAZ = __FAZ__, FLAG = "chuvaFazendasDemo.carregado";
  document.getElementById("demoReset").onclick = function () { try { localStorage.removeItem(FLAG); } catch (e) {} location.search = "?limpar"; };
  try { if (localStorage.getItem(FLAG)) return; } catch (e) {}
  var a = 12345; function rnd() { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }
  function entre(x, y) { return x + rnd() * (y - x); }
  function pad(n, k) { n = String(n); while (n.length < k) n = "0" + n; return n; }
  var hoje = new Date(); hoje.setHours(0, 0, 0, 0);
  function diasAtras(d) { var x = new Date(+hoje - d * 864e5); return pad(x.getDate(), 2) + "/" + pad(x.getMonth() + 1, 2) + "/" + x.getFullYear(); }
  function br(v, c) { return v.toFixed(c).replace(".", ","); }
  var talhoes = [], feats = [], estradas = [];
  FAZ.forEach(function (f) {
    var cols = 3 + Math.floor(rnd() * 2), rows = 2 + Math.floor(rnd() * 2), w = .0068, h = .0056, g = .0005;
    var x0 = f[4] - cols * (w + g) / 2, y0 = f[3] - rows * (h + g) / 2, n = 0, J = function () { return entre(-.0005, .0005); };
    for (var r = 0; r < rows; r++) for (var c = 0; c < cols; c++) {
      n++; var x = x0 + c * (w + g), y = y0 + r * (h + g), cod = pad(n, 3) + "-01";
      feats.push({ type: "Feature", properties: { FAZENDA: f[1], ID_PROJETO: String(f[0]), CD_TALHAO: cod },
        geometry: { type: "Polygon", coordinates: [[[x + J(), y + J()], [x + w + J(), y + J()], [x + w + J(), y + h + J()], [x + J(), y + h + J()]]] } });
      talhoes.push({ faz: f, cod: cod });
    }
    var ym = f[3] + entre(-.001, .001);
    estradas.push({ type: "Feature", properties: { TIPO: "Cascalhada", NOME: "Acesso " + f[1] }, geometry: { type: "LineString", coordinates: [[x0 - .004, ym - .002], [x0 + cols * (w + g) / 2, ym], [x0 + cols * (w + g) + .004, ym + .0015]] } });
  });
  ["NOR", "SUL", "LES"].forEach(function (fr) {
    var pts = FAZ.filter(function (f) { return f[2] === fr; }).sort(function (p, q) { return p[4] - q[4]; }).map(function (f) { return [f[4], f[3]]; });
    estradas.push({ type: "Feature", properties: { TIPO: "Cascalhada", NOME: "Estrada da frente " + fr }, geometry: { type: "LineString", coordinates: pts } });
  });
  // planilha de TPC no mesmo formato da empresa: uma linha por transporte (o corte se repete em cada linha),
  // datas de início como número do Excel, CTO como data
  function serial(d) { var x = new Date(+hoje - d * 864e5); return Math.round((Date.UTC(x.getFullYear(), x.getMonth(), x.getDate()) - Date.UTC(1899, 11, 30)) / 864e5); }
  var ops = ["nom_projeto;id_projeto;cd_talhao;dcr_atividade;vlr_area;data_cto;flag_cto;Vol_Colheita;VolxTPC;Início_Corte;Fim_Corte;TPC_Ponderado;data_cto_transp;flag_cto_transp;Vol_Transporte;Inicio_Transp;Fim_Transp;%Chuva Ajustado"];
  talhoes.forEach(function (t) {
    if (rnd() < .15) return;
    var ini = Math.round(entre(8, 110)), fim = Math.max(0, ini - Math.round(entre(3, 12))), corteAberto = rnd() < .2;
    var vol = entre(1500, 16000), tpc = Math.max(1, Math.round((ini + fim) / 2)), msp = [0, .5, .75, 1, 1, 1][Math.floor(rnd() * 6)];
    var base = [t.faz[1] + " - " + t.faz[2], t.faz[0], t.cod, "CORTE", br(entre(10, 90), 2), corteAberto ? "" : diasAtras(fim), corteAberto ? "" : "S", br(vol, 2), br(vol * tpc, 3), serial(ini), corteAberto ? "" : serial(fim), br(tpc, 3)];
    var r = rnd(), nTr = corteAberto || r < .3 ? 0 : 1 + Math.floor(rnd() * 3), fimTodos = r > .78;
    if (!nTr) { ops.push(base.concat(["", "", "", "", "", msp]).join(";")); return; }
    for (var i = 0; i < nTr; i++) {
      var iT = Math.max(0, fim - 2 - i * 4), comCto = fimTodos || i < nTr - 1, cT = Math.max(0, iT - Math.round(entre(1, 3)));
      ops.push(base.concat([comCto ? diasAtras(cT) : "", comCto ? "S" : "N", br(vol / nTr * entre(.9, 1.05), 3), br(serial(iT) + entre(.2, .9), 4).replace(",", "."), comCto ? br(serial(cT) + entre(.2, .9), 4).replace(",", ".") : "", msp]).join(";"));
    }
  });
  // transporte: real × previsto por dia, nos últimos 45 dias
  var tr = ["Data;Frente;Fazenda;Talhão;Operação;Previsto (m³);Real (m³)"];
  var fimMes = new Date(hoje.getFullYear(), hoje.getMonth() + 1, 0), diasFuturos = Math.round((+fimMes - +hoje) / 864e5);
  for (var d = 44; d >= -diasFuturos; d--) {
    var chuvoso = rnd() < .15;
    ["NOR", "SUL", "LES"].forEach(function (fr, fi) {
      var lista = FAZ.filter(function (f) { return f[2] === fr; }), md = function (x, n) { return ((x % n) + n) % n; }, ativas = [lista[md(Math.floor((d + fi * 3) / 9), lista.length)], lista[md(Math.floor((d + fi * 3) / 7 + 1), lista.length)]];
      ativas.forEach(function (f, j) {
        var tl = talhoes.filter(function (t) { return t.faz === f; }), t = tl[(((d + j) % tl.length) + tl.length) % tl.length];
        var prev = 520 + (f[0] % 7) * 45, fator = chuvoso ? entre(.55, .85) : entre(.86, 1.12);
        tr.push([diasAtras(d), fr, f[0], t.cod, "Transporte", prev, d > 0 ? Math.round(prev * fator) : ""].join(";"));
      });
    });
  }
  function enviar(id, nome, texto, tipo) {
    var inp = document.getElementById(id); if (!inp) return;
    var dt = new DataTransfer(); dt.items.add(new File([texto], nome, { type: tipo }));
    inp.files = dt.files; inp.dispatchEvent(new Event("change", { bubbles: true }));
  }
  var passos = [
    function () { enviar("shpFile", "talhoes-ficticios.geojson", JSON.stringify({ type: "FeatureCollection", features: feats }), "application/geo+json"); },
    function () { enviar("estFile", "estradas-ficticias.geojson", JSON.stringify({ type: "FeatureCollection", features: estradas }), "application/geo+json"); },
    function () { enviar("opsFile", "tpc-ficticio.csv", ops.join("\n"), "text/csv"); },
    function () { enviar("trFile", "transporte-ficticio.csv", tr.join("\n"), "text/csv"); try { localStorage.setItem(FLAG, "1"); } catch (e) {} }
  ];
  function proximo(i) { if (i < passos.length) { passos[i](); setTimeout(function () { proximo(i + 1); }, 700); } }
  if (document.readyState === "complete") setTimeout(function () { proximo(0); }, 600);
  else window.addEventListener("load", function () { setTimeout(function () { proximo(0); }, 600); });
})();
</script>
'''.replace('__FAZ__', json.dumps(faz, ensure_ascii=False))
j = s.rindex('</body>'); s = s[:j] + GER + s[j:]
open(os.path.join(AQUI, 'painel-chuva-demo.html'), 'w', encoding='utf-8').write(s)
print(len(faz), 'fazendas inventadas ->', os.path.join(AQUI, 'painel-chuva-demo.html'))
