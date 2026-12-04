# Indicadores da Frente

Painel por frente de carregamento com três indicadores: chuva em cada fazenda, TPC dos talhões e ritmo de transporte (real × previsto).
Usa os dados gratuitos da [Open-Meteo](https://open-meteo.com/), a mesma fonte das consultas do Excel.

## Como abrir no computador da empresa (sem instalar nada)

1. Baixe o arquivo `painel-chuva.html`.
2. Dê dois cliques nele: ele abre no navegador (Edge ou Chrome).

Ele já vem com as 16 fazendas e busca a previsão sozinho, de novo a cada 30 minutos.

## Arquivo sem dados

O `painel-chuva.html` não leva nenhuma fazenda, coordenada ou planilha dentro. Na primeira vez, cada usuário carrega as planilhas (lista de fazendas, operações, transporte) e os shapes, pela tela inicial, pelas configurações do mapa ou pela pasta conectada. Tudo fica guardado só no navegador daquele computador e continua lá nas próximas aberturas.

## Visual

A fonte é a **Bahnschrift**, que já vem no Windows 10 e 11 (o mesmo desenho DIN das placas de estrada). Nenhuma fonte é baixada da internet; em outros sistemas o painel usa uma fonte parecida do próprio computador. Os rótulos são em letra normal (sem caixa alta), e o número mais importante da tela é o ritmo de transporte: a porcentagem do previsto no período escolhido, com uma régua que mostra onde está o previsto.

## Ritmo de transporte

Fica ao lado do mapa e sempre abre no **mês atual**. **Expandir** (no canto do bloco) deixa o mapa em cima e desce o ritmo para a largura toda; **Recolher** volta.

- **Frente**: os botões do bloco são os mesmos do filtro "Frente" lá em cima. O nome da frente aparece grande no título do painel e em cima do gráfico.
- **Destaque**: quanto do previsto já foi transportado no período, com a régua do previsto. No mês atual, o acumulado vai até o último dia que já tem real lançado.
- **Três quadros** (clique para trocar o período): **mês atual** (acumulado x previsto no mês), **ritmo de transporte dos últimos 7 dias** (média por dia) e um **mês e ano à escolha** (lista com os meses que estão na planilha; o padrão é o mês anterior).
- **Gráfico**: todos os dias do mês, com o eixo em m³/dia e a data. Barra clara = previsto; barra cheia = real, dividida em **madeira segura (chuva)**, verde-escuro, e **madeira de seca**, marrom. A divisão vem da coluna de tipo de madeira da planilha de transporte (valores com "chuva" ou "seca"), se houver; sem ela, o real de cada talhão é dividido pelo **% de madeira segura** desse talhão na planilha de TPC (coluna `% Chuva Ajustado`), ou pela média da fazenda quando a planilha de transporte não tem talhão. Passando o mouse aparecem os m³ e o % de cada uma. Sem nenhuma das duas informações, o real fica numa cor só. Em cima de cada barra, o real e o previsto (aparecem quando há espaço; expanda o bloco para ver em todas).
- **Chuva do dia**: bolinha embaixo de cada data, em escala de azul, com os mm embaixo, para o mês inteiro (o painel busca 62 dias de histórico e 7 de previsão).
- **Comparação**: um gráfico para cada fazenda da frente (ou cada frente, em "Todas"), um embaixo do outro e na mesma escala.
- **Previsto × real por dia**: depois da comparação, tabela com a frente e cada fazenda, linhas Previsto, Real e Δ (entre parênteses quando faltou), uma coluna por dia e o total.

A planilha precisa de colunas de **previsto** e **real**; com **data**, **frente**, **fazenda**, **talhão** e **tipo de madeira** o painel mostra tudo acima. Ela é carregada em **Arquivos** ou **⚙ Configurações**, ou pela pasta conectada.

## Arquivos (pasta, planilhas e abas)

O botão **Arquivos**, no topo, abre uma janela com:

- **Pasta conectada**: conectar (ou trocar) a pasta e ler agora. O painel olha **todas as abas** de cada planilha da pasta.
- **Ou escolha os arquivos**: uma linha para a lista de fazendas, a planilha de TPC e a de transporte. Em cada uma, escolha o arquivo e a **aba** (o painel mostra o que reconheceu em cada aba). Dá para usar **uma única planilha com uma aba para cada coisa**: ao escolher o arquivo numa linha, as outras se preenchem com as abas reconhecidas. **Carregar** lê tudo. A aba escolhida fica guardada e vale também para a pasta conectada.
- **Mapa**: escolher os arquivos de talhões e de estradas.

## Demonstração (dados inventados)

`demo/painel-chuva-demo.html` é o mesmo painel já carregado com 12 fazendas, talhões, estradas, operações e transporte **inventados**, para ver como fica sem precisar das planilhas. Ele guarda tudo num espaço separado do navegador, então não mistura com o painel de verdade. É gerado com `python3 demo/gerar-demo.py` (rode de novo depois de mudar o `painel-chuva.html`). Não é para levar para a TI: o arquivo para a empresa continua sendo o `painel-chuva.html`.

## Modo edição (para pedir mudanças na tela)

Em **⚙ Configurações › Pedir mudanças na tela › Abrir modo edição** (ou abrindo o arquivo com `?editar` no fim do endereço) aparece uma barra embaixo. Clique em qualquer coisa da tela para escolher (**Bloco de fora** escolhe o bloco maior em volta) e use: **Editar texto** (ou dois cliques no texto), **Apagar** (ou tecla Delete), **↑ Subir** / **↓ Descer**, **Escrever nota** (um bilhete amarelo com o que você quer) e **Desfazer** (ou Ctrl+Z). Enquanto o modo está ligado, os botões do painel não funcionam (o clique só escolhe). **Salvar e baixar** gera `pedido-de-mudancas-AAAA-MM-DD.html`: uma cópia parada da tela já editada, com a lista numerada das mudanças em cima, para mandar para quem faz o painel. Nada muda no painel de verdade; recarregar a página volta tudo. Use de preferência a demonstração, para não mandar dado da empresa.

## Abertura e configurações

O painel abre direto com **todas as fazendas da lista**; a frente é escolhida no filtro "Frente" lá em cima. A tela de abertura só aparece quando ainda não há lista de fazendas (para carregar a primeira).

**⚙ Configurações** (no topo, ao lado de Atualizar) reúne: as **regras de chuva** (chuva a partir de 4 mm, chuva forte acima de 6 mm, "chovendo agora"), carregar a **lista de fazendas** e a **planilha de transporte**, **conferir colunas** e **apagar os dados guardados**. O que é do mapa (talhões, estradas, planilha de TPC, pasta, cores) continua em ⚙ Configurações do mapa.

A lista pode vir de uma **planilha do Excel** (.xlsx ou .csv). O painel procura as colunas pelo nome do cabeçalho: nome da fazenda (`fazenda`), coordenadas (`Coordenadas`, ou `Latitude` e `Longitude`), e, se houver, `id`/`Código` e `Frente`. Sem coluna Frente, a frente é o que vem depois do " - " no nome.

## Áreas das fazendas no mapa

Embaixo do mapa, **Carregar áreas (shape, KML)** aceita: `.zip` do shapefile, os arquivos `.shp` + `.dbf` + `.prj` juntos, `.kml`, `.kmz` ou `.geojson`. Shapefile em UTM (SIRGAS 2000, zonas 21S/22S etc.) é convertido para graus no próprio navegador; em coordenadas geográficas também funciona. Outras projeções (por exemplo Policônica) precisam ser exportadas em UTM, geográfico ou KML.

Cada área é ligada a uma fazenda da lista pelo código ou pelo nome (automático, ou escolhendo a coluna em "Ligar pela coluna") e fica com a cor da chuva da fazenda. A barra **Opacidade** deixa as áreas mais ou menos transparentes. As áreas ficam guardadas no navegador e vão junto no arquivo do mês (se não forem grandes demais).

## Pasta conectada (lista e áreas lidas sozinhas)

**Conectar pasta** (na tela inicial ou embaixo do mapa) escolhe uma pasta do computador, da rede ou do OneDrive. O painel lê dela:

- a planilha de fazendas (a primeira `.xlsx`/`.csv` com colunas de fazenda e coordenadas; as que têm "fazenda" no nome vêm primeiro);
- todas as áreas: shapefiles (`.shp` + `.dbf` + `.prj`, inclusive em subpastas), `.zip`, `.kml`, `.kmz`, `.geojson`.

O navegador lembra a pasta. Em cada visita ele pede uma confirmação (o clique em **Iniciar** ou em **Ler pasta** já serve) e o painel lê a pasta de novo; enquanto aberto, confere a cada 30 minutos se algum arquivo mudou. Funciona no Edge e no Chrome.

## Madeira segura, volume e TPC por talhão

**Carregar planilha de operações** (embaixo do mapa, ou deixando a planilha na pasta conectada) lê uma planilha com as colunas `ID`, `id_projeto`, `cd_talhao`, `data_operacao`, `vlr_volume_ajustado`, `% Madeira Segura` e `TPC`. As linhas são juntadas por talhão:

- volume ajustado: soma;
- madeira segura: média ponderada pelo volume;
- TPC: dias desde a operação mais antiga do talhão, contados até hoje (a planilha mostra que TPC = hoje − data da operação);
- primeira e última operação.

Cada talhão é ligado ao shape pelo código do projeto + código do talhão (007-01, 7-01 e 00701 valem igual) ou pelo ID completo (6194007-01). Se a ligação automática falhar, escolha as colunas do shape em "Ligar talhões".

No mapa, a **legenda** fica assim: **TPC** (vermelho abaixo de 30 dias, amarelo de 30 a 45, verde acima de 45), **Transporte** (ícone de grua = **em transporte**: talhão com real lançado na planilha de transporte nos últimos 7 dias e ainda sem CTO; cinza-escuro = **transporte finalizado**, que é o talhão com CTO), **Estradas** e **Vegetação** (**Floresta em pé**: talhão que não está na planilha de TPC, verde-claro com desenho de árvores). Clicando numa cor da legenda dá para trocar a cor, a opacidade e o **preenchimento** dos talhões: **Lisa**, **Hachura** (listras diagonais) ou **Árvores**. Fica guardado no navegador. O topo não tem mais o seletor "Momento": o mapa e as fazendas mostram a chuva de agora. No mapa, os talhões são sempre pintados pelo TPC: **vermelho** abaixo de 30 dias, **amarelo** de 30 a 45 dias, **verde** acima de 45 dias (contorno branco para destacar do satélite). A madeira segura aparece na tabela e ao passar o mouse. Passando o mouse aparecem volume, madeira segura, TPC e datas. A seção **TPC** (recolhida; clique no título para abrir) traz a tabela, que ordena por fazenda, talhão, madeira segura, volume, TPC, última operação ou chuva; o botão **Ver** leva o mapa até o talhão. A última coluna, **Registros na planilha**, diz quantas linhas da planilha de operações foram somadas em cada talhão. **Ampliar mapa** (no canto do mapa) deixa o mapa na largura toda e mais alto; **Reduzir mapa** volta.

O componente do mapa (Leaflet 1.9.4, licença BSD-2) vem embutido no arquivo; da internet vêm só as imagens do satélite e das ruas (server.arcgisonline.com). Para o mapa continuar leve, os contornos são simplificados ao carregar (tolerância de cerca de 1 metro) e desenhados em canvas.

## Ritmo de transporte com o planejado e o real em abas separadas

Em **Arquivos**, as linhas **Ritmo: planejado** e **Ritmo: real** recebem uma aba cada (podem ser da mesma planilha, por exemplo `T_Planejado` e `T_Real`). O painel reconhece as abas pelo nome ("planejado" / "real").

- **Planejado**: data (`Data transporte`), volume (`Volume transporte`), projeto (`ID Projeto`), talhão (`ID_Talhão`) e o tipo de madeira (`Chuva`: Seca ou Chuva).
- **Real**: data (`data_fim_carregamento`), volume (`Volume_Ajustado`), projeto (`ID-Projeto`), talhão (`id_talhao`) e a frente (`Frente Carregamento`).
- Os dois lados são somados por dia, fazenda e talhão. O real usa o tipo de madeira do mesmo talhão no planejado, então a barra do real já sai dividida em madeira segura (chuva) e madeira de seca sem estimar.
- A frente de cada fazenda vem da lista de fazendas (a mesma do filtro do topo); se a fazenda não estiver na lista, vem da coluna de frente do real.
- Dá para carregar só um dos lados: o outro continua o que estava guardado. Uma aba com planejado e real juntos (formato antigo) também pode ser escolhida na linha do planejado.

## Transporte hoje e transporte finalizado

Uma planilha à parte (pode ser um arquivo só com duas abas), carregada em **Arquivos**:

- Aba **Transporte hoje**: os talhões em transporte agora. Eles ganham a **grua** no mapa e na tabela de TPC.
- Aba **Transporte finalizado**: os talhões com o transporte terminado. Ficam como **Transporte finalizado** (cinza-escuro no mapa, sem TPC).

Na aba de transporte finalizado podem vir as colunas `data_operacao` e `data_cto`: com a coluna de CTO, o talhão só fica finalizado quando **todas as linhas dele têm a data do CTO** (até hoje); linha sem CTO quer dizer que ainda falta transporte. Talhão que está na aba de hoje **sempre** ganha a grua e nunca fica finalizado, mesmo que as viagens anteriores já tenham CTO (um talhão pode ser trabalhado por meses). Só fica finalizado quando todas as operações têm CTO e ele não está mais na aba de hoje. Passando o mouse no talhão aparece quantas viagens têm CTO.

Cada aba só precisa do projeto (código, como `id_projeto`, ou o nome da fazenda) e do talhão (`cd_talhao`), ou do ID completo do talhão. O painel reconhece as abas pelo nome ("hoje", "em transporte", "grua" / "finalizado", "concluído"); se o nome for outro, escolha a aba na janela. As colunas podem ser conferidas em **Conferir colunas**.

Enquanto a lista estiver carregada, é ela que manda: a grua deixa de vir da planilha de ritmo (real dos últimos 7 dias) e o "transporte finalizado" deixa de vir do CTO da planilha de TPC. O botão **Tirar** na janela Arquivos volta ao jeito anterior. Talhão da lista que não está na planilha de TPC não aparece no mapa (a janela mostra quantos foram achados).

## Planilha de TPC (formato da empresa)

O painel lê a planilha com as colunas `ID-Talhão`, `id_projeto`, `cd_talhao`, `nom_projeto`, `data_cto`, `flag_cto`, `Volume_Total` e `TPC_Ponderado`:

- **Colhido**: o talhão que tem `data_cto` preenchida (até hoje, inclusive) ou `flag_cto` marcada (S) já foi colhido. No lugar do TPC aparece **Colhido** (na tabela e no mapa, em cinza-escuro). Só a planilha decide isso: o que estiver escrito no shape não marca talhão como colhido.
- **Floresta em pé**: talhão do shape que não está na planilha (ou está sem TPC) fica verde-claro com árvores desenhadas.
- **TPC**: vem da coluna `TPC_Ponderado`. Se a planilha não tiver coluna de TPC, é contado pelos dias desde a data da operação.
- O nome da fazenda vem da lista de fazendas; se o projeto não estiver na lista, vem de `nom_projeto`.
- **Madeira segura**: vem da coluna `% Chuva Ajustado` (ou de uma coluna com "madeira segura" no nome). A coluna só aparece na tabela se a planilha tiver essa informação.

## Conferir colunas

Para saber se cada informação está saindo da coluna certa: **Conferir colunas** (embaixo do mapa, em Configurações do mapa › Operações; no topo do Ritmo de transporte; no rodapé; e na tela inicial, depois de carregar a lista de fazendas). A janela mostra, para cada informação que o painel usa, a coluna da planilha de onde ela sai e os valores das 3 primeiras linhas; **Ver a planilha** mostra as 20 primeiras linhas com as colunas usadas destacadas. Se alguma estiver errada, escolha a coluna certa (ou "Não usar") e clique em **Aplicar e ler de novo**. A escolha fica guardada pelo nome da coluna e vale nas próximas leituras (inclusive pela pasta conectada). **Deixar tudo automático** volta à escolha do painel. Se a página foi fechada depois de carregar a planilha, o painel pede para escolher o arquivo de novo.

## Número do talhão no mapa

Passando o mouse (ou tocando com o dedo, no celular) sobre um talhão aparece uma caixinha com o **número do talhão** em destaque, a fazenda e o projeto, os dados da planilha de TPC (madeira segura, volume, TPC ou colhido) e a chuva da fazenda. No celular, o toque só mostra a caixinha (não rola a página), e o quadro de camadas fica recolhido num ícone no canto do mapa.

## Ligação do shape com a planilha de TPC

Cada polígono do shape é ligado à planilha só pelo **campo de projeto + campo do número do talhão** do shape (ou por um campo com o ID completo, como 6194-007-01). Esses campos são escolhidos uma vez para o shape todo, pelo nome (ID_PROJETO, CD_TALHAO…). Se o talhão do shape não existir na planilha, ele fica **sem informação**: nunca pega o dado de outro talhão. O número que aparece ao passar o mouse é sempre o do próprio polígono.

Para conferir: **Configurações do mapa › Talhões › Conferir campos do shape** (ou a aba "Shape dos talhões" em Conferir colunas). Mostra os campos usados com os primeiros talhões, quantos talhões ligam à planilha e avisa se algum talhão da planilha ficou ligado a mais de um polígono (sinal de campo errado). Dá para trocar o campo e clicar em **Aplicar**.

## Cores do mapa

Cada cor do mapa pode ser trocada: clique no quadradinho da legenda embaixo do mapa, ou em **Configurações do mapa › Cores**. Abre um seletor com quadro de cor, faixa de cores, RGB, conta-gotas (pega uma cor da tela, no Edge e no Chrome), cores já usadas no mapa e **opacidade própria de cada cor**. Dá para mudar as três faixas de TPC, talhão sem TPC, colhido, contorno dos talhões, estradas e borda das estradas. A opacidade de cada cor é multiplicada pela barra "Opacidade dos talhões". **Voltar às cores padrão** desfaz tudo. As cores ficam guardadas no navegador de cada pessoa.

## Estradas cascalhadas

Em **Configurações do mapa › Estradas**, carregue o shape de estradas (linhas: `.zip`, `.shp`+`.dbf`+`.prj`, `.kml`, `.kmz`, `.geojson`). Elas ficam numa camada separada, por cima dos talhões, em bege com contorno escuro, e podem ser ligadas e desligadas no canto do mapa ("Estradas cascalhadas"). Na pasta conectada, arquivos de linhas viram estradas e de polígonos viram talhões automaticamente.

Em **Configurações do mapa › Estradas** dá para ajustar:

- **Espessura** (1 a 14 px): fica do mesmo tamanho na tela em qualquer zoom;
- **Listrada (duas cores)**: a estrada alterna a **Cor 1** e a **Cor 2**, com **Tamanho da listra** ajustável;
- **Cor 1**, **Cor 2** e **Borda**: abrem o seletor de cor, cada uma com sua opacidade (borda com opacidade 0 = sem borda).

## Configurações do mapa

Os botões de carregar talhões, estradas, pasta e planilha de operações ficam em **⚙ Configurações do mapa** (recolhido). Embaixo do mapa ficam visíveis só a opacidade (100% por padrão) e um resumo do que está carregado.

## O que aparece

- **Mapa**: mapa de verdade, com zoom, satélite (padrão) ou mapa de ruas, e nomes de estradas (Esri). Em Configurações do mapa, "Mostrar só os talhões da frente escolhida no topo" (sempre marcada ao abrir) deixa no mapa e na tabela de TPC só os talhões das fazendas da frente escolhida. As fazendas são pintadas pela chuva do momento escolhido; fazenda com chuva pulsa. Se a rede bloquear o mapa, aparece um mapa simples no lugar.
- **Momento**: Agora, Hoje, Amanhã e os próximos dias. O botão ▶ passa os dias um a um, como um radar.
- **Frente**: filtra as frentes de carregamento RRP, CPG, ACL etc. (o que vem depois do " - " no nome).
- **Chuva** (faixa do topo): quantas fazendas estão com chuva agora, no dia escolhido, nas próximas 24 h e quanto choveu nos últimos 7 dias.
- **Chuva por fazenda** (recolhida; clique no título para abrir): para cada fazenda, se está chovendo agora, a chuva hora a hora nas próximas 24 h, a previsão dos próximos 7 dias e o total dos últimos 7 dias.
  Clique numa fazenda para abrir as próximas 48 h, o histórico, a comparação dos modelos e os atalhos **Abrir no Windy** e **Abrir no Google Maps**.

## Modelos de previsão

O seletor de modelo fica recolhido dentro da **comparação dos modelos, em mm por dia**: abra **Chuva por fazenda**, clique numa fazenda e, embaixo da comparação, em "Modelo usado no painel". Junto está a explicação de cada um: **ECMWF** (europeu, o padrão do Windy), **GFS** (americano), **ICON** (alemão) ou a **Média** dos três. A escolha vale para o painel todo. Abrindo uma fazenda, a **comparação dos modelos em mm por dia** mostra o que cada um prevê. São previsões de modelo, não medição; o painel busca 14 dias de histórico e 7 de previsão.

## Regras (botões − e + na tela)

| Situação no dia | Padrão |
|---|---|
| Sem chuva | menos de 4 mm |
| Chuva | de 4 a 6 mm |
| Chuva forte | acima de 6 mm |
| Chovendo agora | modelo indica 0,5 mm/h ou mais na hora atual |

## Ajuste manual

Foi retirado. A chuva de cada fazenda vem sempre do modelo escolhido.

## Lista do mês, logo e arquivo para compartilhar

- A lista colada fica salva no navegador daquele computador.
- **Baixar painel com esta lista** gera um novo `.html` com a lista, as regras e a logo dentro. Guarde um por mês ou mande pelo Teams.
- A logo é sempre a da MS Florestal (branca), embutida no arquivo.

## Trocar a lista de fazendas

No fim da página, em **Lista de fazendas**, cole as colunas do Excel (`id`, `fazenda`, `Coordenadas`).
As coordenadas podem estar em graus (`19°52'39.33"S 53°01'08.98"W`) ou em decimal, em duas colunas.

## Memória e arquivos grandes

- Planilhas são lidas aos pedaços: só o resumo por talhão fica na memória (250 mil linhas × 14 colunas: cerca de 13 MB, contra 104 MB antes).
- Do shape de talhões só são guardados os talhões das fazendas da lista ou dos projetos da planilha de operações (se nenhum ligar, guarda todos). Um shape de 20 mil talhões com 48 da lista passou de 337 MB para 3 MB.
- O mapa desenha por padrão só os talhões das fazendas marcadas ("Desenhar só talhões das fazendas marcadas", nas configurações do mapa).
- A pasta conectada só é relida ao abrir se algum arquivo mudou; arquivos acima de 400 MB são ignorados e são lidos no máximo 80 arquivos.

## Se o painel travar ou der "Out of Memory"

- Abra com `?seguro` no fim do endereço (ex.: `.../painel-chuva.html?seguro`): o painel abre sem carregar os shapes, a planilha e a pasta guardados.
- Para apagar tudo o que o painel guardou neste computador: botão **Apagar dados guardados neste computador** (no fim da página) ou abra com `?limpar` no fim do endereço.

## Se não carregar

Se aparecer "Não foi possível buscar a previsão", a rede está bloqueando `api.open-meteo.com` no navegador.
Peça à TI para liberar esse endereço. Enquanto isso, o painel mostra dados de exemplo.

Os valores são do modelo de previsão (não são medição de radar nem de estação).

## Power BI (pasta `powerbi/`)

Kit para montar o mesmo relatório no Power BI, com atualização automática:

- `guia-powerbi.html`: passo a passo com botão de copiar em cada código (abra no navegador)
- `Fazendas.xlsx`: planilha da lista do mês (tabela "Fazendas")
- `consultas-power-query.pq`: as consultas do Power Query
- `medidas-dax.dax`: tabelas de limite e medidas
- `tema-msflorestal.json`: tema com as cores da MS Florestal

O guia é gerado a partir dos arquivos `.pq` e `.dax` com `python3 powerbi/gerar-guia.py`.
