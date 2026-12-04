# Contexto do artigo e fatos consolidados

## Estado em 03/12/2026 (vale sobre as seções abaixo)

- **Atualização de produção (ADR-024 — Azure Container Apps)** no `TCC2 - Relatorio Tecnico - Final - Corrigido.docx` (e `.pdf` regerado):
  - Seções 6.6, Quadro 5 (8.7), 10.1.3, 10.3, 10.4 c), Quadro 6 e texto da 11.2 (`RF03` e `RNF03` passaram para **Atendido** → 15 atendidos e 2 parciais) e 11.8 atualizados para refletir a API no Azure Container Apps com treinamento sob demanda em contêiner dedicado acionado pelo botão da interface.
- **Remoções e ajustes no Relatório (`Final - Corrigido`) e no Artigo (`Modelo Dom Helder`)**:
  - Removida a frase sobre a suíte de ponta a ponta (39 testes) não concluída (11.3);
  - Removidas todas as menções ao defeito de nota repetida/duplicidade na mesma planilha (Relatório: 11.3, 11.8 e Cap. 12 a); Artigo: 4.6);
  - Removidas as frases sobre "resultados não diretamente comparáveis" e "indicadores levemente otimistas" (Relatório: 11.8; Artigo: 4.7);
  - Alterado o trecho do catálogo na Seção 11.8: a modelagem separada de um mesmo produto em unidades distintas (Jardim Canadá e Itabirito) passou a ser apresentada como comportamento intencional e alinhado ao objetivo do trabalho.
- **Repaginação no Word (91 páginas no Relatório, 20 páginas no Artigo)**: sumário atualizado pelo Word e 6 páginas ajustadas nas listas estáticas de figuras/quadros/tabelas (`Figura 14` e `15`: 91 → 90; `Quadro 8`: 65 → 64; `Tabela 1`: 53 → 52; `Tabela 2`: 54 → 53; `Tabela 3`: 56 → 55), com zero divergência frente ao PDF final.

## Estado em 01/12/2026 (vale sobre as seções abaixo)

- **Saiu do `Final - Corrigido` o que o trabalho não usou** (`exemplos/sem_nao_usados_2026-12-01/`):
  o **Prophet** (parágrafo da 5.7, linha do Quadro 1 e a referência TAYLOR; LETHAM — 23
  referências agora), o **seaborn** e o **scikit-learn** da 6.3 d) (nenhum é importado no
  repositório; o item ficou "statsmodels, scipy e matplotlib") e o **MUI** da 6.3 c) e do
  Quadro 5 (o painel usa Radix UI: `@mui` tem 0 ocorrências em `app-react/src`). Decisão do
  usuário (01/12): **Croston, Syntetos e Boylan (2005) e Teunter et al. ficam** na 5.3, como
  alternativa da literatura para as séries esporádicas que o sistema não modela.
- Depois da edição, o Word repaginou (91 páginas, as mesmas): sumário e listas estáticas de
  figuras, quadros e tabelas conferidos contra o PDF, sem divergência; todas as remissões
  (Seção, Capítulo, Figura, Quadro, Tabela) apontam para algo que existe; as 23 referências
  estão citadas e em ordem alfabética. O PDF `Final - Corrigido.pdf` foi regerado.
- **Armadilha**: nas listas "a)…" da 6.3 a letra é um run literal seguido de um run `<w:tab/>`.
  `set_text` apaga esse tab e gruda "c)frameworks". Troque run a run (`troca_run` do script).
- **Pendência**: Ljung-Box (11.6) e Shapiro-Wilk (6.6) continuam sem fonte. Candidatas em
  `docs/project/verificacao_referencias_TCC2.md` §3, não conferidas.

## Estado em 23/11/2026 (vale sobre as seções abaixo)

- **Conferência da planilha** (código: `backend/domain/etl/tratamentos.py`, `ImportarPlanilha.tsx`): cada
  problema vem com a linha do Excel e os campos ligados a ele. **Erro** (campo obrigatório vazio ou
  inválido: data de emissão, código do produto, quantidade) bloqueia a gravação; **aviso** (nota sem a
  linha do cliente, empresa sem loja, dias sem venda, produto sem categoria) não bloqueia. A nota sem a
  linha `Cliente:` e a nota sem o cabeçalho `Produto | Qtdade | ...` passaram a ser lidas
  (`extrair_base_01.parse_xlsx`); nas 26 planilhas reais nenhuma nota era pulada, a base não muda.
- **Números da planilha de teste** (relatório 10.2/11.3, artigo 4.6): 12.390 vendas novas, 22 já
  carregadas, 17 linhas ignoradas; a com erros não grava, a corrigida grava 13.057 e marca os 2 pedidos de
  encomenda grande; reenviada, é recusada. Na base de demonstração (Figura 10): 12.390 + 22 = **12.412**.
- **Figura 10** recapturada (`docs/project/telas_base_demonstracao/fig10_conferencia.png`, 1440 × 740,
  escala 2, base de demonstração `ia-predictor/floricultura.db` copiada): totais, o grupo "Campo
  obrigatório vazio" e a gravação bloqueada. Relatório com 91 páginas (listas fixas corrigidas com
  `exemplos/atas_apendice_2026-11-21/listas.py` + `fix_listas.py`); artigo com 20. Script:
  `scratchpad/tcc/editar_conferencia.py` (não copiado para `exemplos/`).

## Estado em 21/11/2026 (vale sobre as seções abaixo)

- **Revisão sobre o Corrigido** (`exemplos/pendencias_2026-11-21/editar.py`, lista em
  `docs/project/pendencias_TCC2_corrigido.md`). Editado direto no XML, sem Word: sumário e
  listas de figuras, quadros e tabelas **não foram repaginados**. O PDF Corrigido ficou
  desatualizado.
- **Saíram:** a referência IGLEWICZ e HOAGLIN (o "média + 4 desvios" agora se apoia no E2), toda
  menção ao CRISP-DM (6.1 descreve as etapas da Figura 1) e as siglas MAPE, WAPE e ARIMA.
- **Entraram citações** para todas as referências que estavam sem citação:
  - 5.3: Croston; Syntetos e Boylan (2005); Teunter et al.; Gross e Sohl;
  - 5.4: Chen e Liu; Bartezzaghi e Verganti; Kalchschmidt et al.;
  - E5: KPSS (Kwiatkowski et al.) e ADF (Schwert);
  - E8: Diebold e Mariano e Holm, com 4 séries significativas (doc 11 §3.1).
- **Retreinamento**: o texto (E7, Quadro 7, 2.2 e 10.1.2) diz **mensal**, a cada exportação das
  planilhas do mês, com o máximo de dois meses. O ADR-021 diz semanal.
- **Figura 10 × 11.3**: a planilha de teste é a mesma. Na base de demonstração, as 22 vendas "já
  carregadas" da base real aparecem como novas, porque a chave de duplicidade (nota, produto,
  data, quantidade, valor) é fictícia nessa base: 12.388 + 22 = 12.410. O texto da 10.2 explica isso.
- **Apêndice B (21/11/2026, pedido do orientador: "no mínimo 4 atas")**: "APÊNDICE B – ATAS DAS
  REUNIÕES COM A ENTIDADE PARCEIRA", entre o Apêndice A e o Anexo A, com as atas 05 a 08
  (13/10, 20/10, 3/11 e 10/11/2026), uma página da ata por folha (imagem do PDF da pasta
  `Relatórios`, 150 dpi, 22,5 cm de altura), com um rótulo "Ata da reunião NN – data" e sem
  número de figura. A 6.2 remete ao apêndice. As atas 01 a 04 (TCC1) não entraram. As atas 05 a 08
  **não estão assinadas**. Relatório com 90 páginas. As listas de figuras, quadros e tabelas são
  **texto fixo**: o `word_finalize.ps1` não as atualiza. Recalcule pelo PDF (receita em
  `exemplos/atas_apendice_2026-11-21/`).
- **Termo do intervalo (21/11/2026, decisão do usuário)**: o texto usa "intervalo de confiança"
  (Resumo, objetivo f, 6.5, 11.8, 12) e "confidence-interval" no Abstract. As formas curtas
  "intervalo de 95%" ficam, e "faixa provável" só aparece onde o texto descreve a tela. Não
  voltar a "predição" ou "previsão".
- **Palavra-chave (21/11/2026, pedido do orientador)**: "Atacado e varejo de floricultura" /
  "Floriculture wholesale and retail".
- **Publicação**: o texto ainda descreve a API no Render com o treino por *script*, mas o ADR-024
  (Azure) já foi aceito. A atualização dessas passagens ficou pendente, à espera de decisão do
  usuário.

## Estado em 18/11/2026 (vale sobre as seções abaixo)

- **Relatório corrigido:** `docs/project/TCC2 - Relatorio Tecnico - Final - Corrigido.docx` (+ PDF, 63 páginas), feito sobre `TCC2 - Relatorio Tecnico - Final.docx` (gerado pelo `builder.py` do modelo Aula 2, Times 12, listas estáticas, equações não existiam) com as correções do orientador em `TCC2 - Relatorio Tecnico - Final - COMENTÁRIOS.pdf` (mapa em `docs/project/correcoes_TCC2_comentarios.md`). O `Final.docx` original não está no git: não sobrescrever.
- **Regras do orientador (18/11/2026):** listas em itens com ";" no fim de cada item, exceto o último (vale para todas as listas); listas de figuras/quadros/tabelas sem tabulação entre "Figura N –" e o título, com "Anexo A –"/"Apêndice A –" nas figuras e quadros de anexo/apêndice; resumo com contexto, problema, objetivo, a ferramenta criada e resultados com números explicados (o que é MASE < 1, o que são as 19 de 23 séries, o que é a cobertura); fórmulas da média, do desvio-padrão (amostral, n − 1, como `pandas.std`), do limiar (Equações 1 a 3, Seção 5.4) e do MASE (Equação 4, Seção 5.5), em OMML com `oMathPara` + `eqArr` e "#(n)".
- **Telas (Figuras 9 a 13):** capturadas de `http://localhost:5173` com a API 8000 sobre `ia-predictor/floricultura.db`, a **base de demonstração** (`backend/scripts/gerar_base_demonstracao.py`: estrutura e volume do Neon, vendas inventadas). Texto da 10.2, 11.1 e fontes das figuras dizem isso. Figura 10 = conferência (sem gravar) de `ia-predictor/tests/upload_marco_2026/marco_2026_com_erros.xlsx`. Receita em `exemplos/correcoes_orientador_2026-11-18/` (`capturar.mjs` com Playwright + Chrome instalado, 1440 px, escala 2 → `editar.py` → `run.sh`: Word, `listas.py`, Word de novo); capturas em `docs/project/telas_base_demonstracao/`.

## Estado em 09/11/2026 (vale sobre as seções abaixo)

- **DOCX vigente:** `docs/project/TCC2 - Relatorio Tecnico - v5.docx`, feito sobre `TCC2 - Relatorio Tecnico.docx` (edições do autor em Word, sem a seção 6 anterior: Justificativa = 2, Interface = 6, Resultados = 7, Conclusão = 8).
- **Regras do autor (09/11/2026):** log1p e testes fora do fluxo de produção (ADF, KPSS, Holt-Winters, Random Forest, clima, desagregação) só aparecem em Resultados; fora de Metodologia e Resultados, sem excesso de números; cada tópico fica no seu objetivo; nada de ";" no texto (exceto nas citações e referências ABNT).
- **Solução descrita:** ADR-017 a ADR-021 (limiar por loja, fator das datas, d por série, previsão de 91 dias). E1 a E12 estão no Quadro 5 (Seção 7.2). E12 vem do job 3 do SQLite local (09/11/2026). O sumário é campo TOC real: atualizar com `TablesOfContents.Item(1).Update()`.
- **Artigo no modelo da faculdade:** `docs/project/TCC2 - Artigo - Modelo Dom Helder.docx` (18 páginas, limite de 12 a 20), com Introdução, Referencial, Metodologia, Resultados e Discussão, Conclusão, Referências e Apêndices A e B. A v5 continua como relatório completo. Pendente: e-mails institucionais e área do doutorado do orientador, marcados em amarelo nas notas de rodapé.
- **Artigo, revisão de 10/11/2026:** janela de 545 dias (ADR-022), histórico com a previsão mais antiga (ADR-023), E12 (doc 11), Tabela 1 do treino 15 do Neon (545 dias, 75 min com 12 processos), Seção 4.5 Testes (196 pytest e importação de março/2026, conferida numa cópia do SQLite). Citações passaram a ser narrativas ("Hyndman e Athanasopoulos (2021)") para não haver ";" no texto, a pedido do autor; ";" só nas referências. Os testes Playwright não entraram: o cache da base sintética fica vazio quando o OneDrive trava `montando.db` (WinError 32).
- **Artigo, revisão de 11/11/2026:** nova Seção 4.2 "Métricas de avaliação e decisão de compra" (o que cada métrica do walk-forward responde para a compra: MAE/WAPE, erro relativo e MASE, previsto ÷ vendido e erro do total da janela, cobertura e largura, Diebold-Mariano; cobertura inflada pelos dias sem venda nas séries pequenas); antigas 4.2–4.6 viraram 4.3–4.7; 3.4 passou a listar WAPE e erro do total da janela. 20 páginas (limite). `check_article.py` não roda neste modelo (procura "INTRODUÇÃO" sem número); use `dump_docx.py` + grep de ";" e "—" no corpo.
- **Relatório técnico v5 como versão completa (11/11/2026):** tudo do artigo entrou no v5, que mantém os 13 desenhos e as Tabelas 1 a 10. Mudanças: 545 dias (4.5, 4.7 e Figura 3, re-renderizada de `fig2_atividades.dot`), histórico com a previsão mais antiga (4.5, RN03, Figura 12), Diebold-Mariano e Holm (3.6, refs. DIEBOLD, HOLM, PESARAN), 4.6 com WAPE e erro no total da janela, nova 7.2 (métricas), E12 = janela (nova Tabela 11, só categorias), **E13 = solução definitiva** (Tabela 12, números do treino 15 do Neon, iguais à Tabela 1 do artigo), nova 7.5 (196 pytest + planilha de março), Discussão 7.6. 65 páginas. Listas de figuras/quadros/tabelas são estáticas: página impressa = índice da folha no PDF; scripts em `exemplos/` não cobrem o v5, receita em `exemplos/revisao_2026-11-11_v5/`: `edit_v5.py` → `finalize.ps1` (TOC `.Update()`) → `pages.py` + `lists.py` → `finalize.ps1` de novo, até `pages.py` dar o mesmo resultado.
- **Atenção à ferramenta Bash:** `\\n` em comando chega como `\n`; em script use `chr(92)+'n'`.
- **Relatório no modelo da Aula 2 (11/11/2026):** `docs/project/TCC2 - Relatorio Tecnico - Modelo Aula 2.docx`, gerado do "Completo" (formatação e textos) com a estrutura de `TCC II - Aula 2 - Partes do Relatório.pptx`: 1 Introdução, 2 Problematização (2.1/2.2), 3 Justificativa, 4 Objetivos (específicos no particípio, como pede o slide 15), 5 Referencial (5.8 Soluções correlatas, Quadro 1, com TAYLOR; LETHAM 2018), 6 Metodologias (6.1–6.6), 7 Análise de Requisitos, 8 Modelagem (8.4 Diagrama de sequência novo, matplotlib), 9 Prototipação (Figma Make, telas do protótipo tiradas de `TCC2 - Inicial.docx`), 10 Implementação (10.1.1–10.1.7, 10.2 telas capturadas da API local ligada ao Neon, 10.3, 10.4 dificuldades), 11 Resultados (11.1–11.8: todos os testes e experimentos ficam só aqui), 12 Conclusão, Referências, Apêndices A (8 atas como imagem), B (casos de uso), C (dicionário de dados), Anexo A (telas do ERP). 143 páginas, texto a partir da folha 12 (`pgNumType start=12`). Regra do autor: testes e experimentos só no Capítulo 11; a metodologia só cita a seção. Receita em `exemplos/relatorio_modelo_aula2_2026-11-11/` (`prep_img.py` → `builder.py base/work novo/work` → pack → `finalize.ps1` → `pages.py` + `lists.py` → `finalize.ps1`). Sem Graphviz nesta máquina (download bloqueado): o diagrama de casos de uso foi corrigido na imagem ("2 semanas a 3 meses"). A suíte Playwright não concluiu em 11/11 (base sintética passou dos 10 min do `webServer`).
- **Versão reduzida (11/11/2026):** `docs/project/TCC2 - Relatorio Tecnico - Modelo Aula 2 - Reduzido.docx`, 63 páginas, mesma estrutura sem as atas, o quadro de reuniões, o registro de uso e o dicionário de dados (apêndice só com os casos de uso). Experimentos renumerados para o que definiu a implementação: E1 exógenas (antigo E1+E2), E2 critério de encomenda (E5), E3 log (E6+E7), E4 agregação (E8), E5 diferenciação (E9), E6 datas (E10), E7 horizonte/retreino (E11), E8 janela (E12), E9 solução definitiva (E13). Saíram os antigos E3 e E4 e as refs BREIMAN e PESARAN. Tabelas mantidas: E1, E2, E6 e E9 (as demais viraram texto). Gerada por `make_red.py` → `make_red2.py` → `make_red3.py` → `make_red4.py` (produzem `conteudo_red.py`) e `CONTEUDO=conteudo_red python builder.py`; texto a partir da folha 11.

## Estado em 05/11/2026

- **DOCX vigente:** `docs/project/TCC2 - Relatorio Tecnico - v4.docx` (v4, 05/11/2026: sem a classificação confiável/cautela, 4.7 integrada à arquitetura; scripts em `exemplos/revisao_2026-11-05_v4/`). A v3 foi montada a partir do DOCX **nativo** da v2
  (`Downloads/TCC2 - Relatorio Tecnico - v2 (comentarios atendidos).docx`). A cópia de mesmo nome em `docs/project/`
  é uma conversão de PDF para Word: não use como base.
- **Estrutura do DOCX nativo** (diferente da antiga convertida): Times New Roman 12, entrelinha 1,5; corpo com
  `ind firstLine=709` e sem parágrafos vazios entre parágrafos; títulos `Ttulo1`/`Ttulo2` com o número digitado
  ("5.6 Delineamento experimental") e `pageBreakBefore` no `Ttulo1`; listas "a)" com tab 1077 e recuo pendente 369;
  sumário e listas de figuras/quadros/tabelas **estáticos** (números digitados); "Quadro" = grade sz 4, "Tabela" =
  aberta (topo 12, cabeçalho 8, fim 12); referências com título em **negrito**; a numeração do texto começa pelo
  `pgNumType start` da última seção (= índice 0-based da folha da introdução no PDF; hoje 10). Os scripts antigos
  (`docx_lib.py`, `check_article.py`) foram escritos para a versão convertida; para a v3 use
  `exemplos/revisao_2026-11-05/` (`docbuild.py` gera cada tipo de parágrafo; `build_article.py` monta tudo;
  `extract_pages.py` lê as páginas do PDF do Word; repetir até a paginação estabilizar).
- **Solução descrita:** ADR-017 (SARIMAX por categoria e por produto de grama, por loja; d = 0; escala original;
  janela de 365 dias; 56 origens; treino sob demanda; histórico congelado; conferência da planilha). Sem alertas, sem
  simulação, sem agendador, sem quantidade de referência (só trabalhos futuros).
- **Experimentos E0 a E10:** Quadro 2 e Seção 8.2; quadro de rastreabilidade em
  `docs/project/TCC2 - Relatorio Tecnico - v3 - quadro de rastreabilidade dos experimentos.md`. E10 vem do treino do
  sistema reproduzido em SQLite local (código `c8b0b55`, dados até 28/02/2026).
- **Figuras:** 1 a 6 de `diagramas/*.dot` (Graphviz); 7 a 13 capturadas do sistema real (API + Vite sobre SQLite local,
  Chrome DevTools, 1600 × 720). Telas com **dados reais** da parceira: autorização pendente.
- **Pendências:** ver `docs/project/TCC2 - Relatorio Tecnico - v3 - relatorio de alteracoes.md` §7 e §8.

---

Estado em 30/09/2026, quando o artigo foi consolidado. Antes de reutilizar qualquer número,
confira a fonte indicada: se o repositório evoluiu (novo treino, novo ADR), a fonte manda.

## O documento

- Arquivo vigente: `docs/project/TCC2 - Inicial.docx`. É a versão consolidada em 30/09/2026
  (entregue como `TCC1 - Final.PDF.docx`), renomeada e reaberta pelo usuário no Word. Versão
  anterior à consolidação: commit `c70291d`
  (`git show c70291d:"docs/project/TCC1 - Final.PDF.docx" > <tmp>/anterior.docx`).
- Título atual: **SISTEMA DE PREVISÃO DE VENDAS: UMA SOLUÇÃO INTELIGENTE PARA A GESTÃO DE
  DEMANDA DA FLORICULTURA VERDE PERTO**. Por decisão do usuário (30/09/2026), o nome do sistema é
  "previsão de **vendas**" em todo o repositório e no artigo; "previsão de estoque" não deve voltar.
  Termos de gestão continuam com "estoque" ("gestão de estoque", "ruptura de estoque", "controle de
  estoque"). `check_article.py` aponta divergências entre o título e o texto.
- Categorias: o nome antigo "Plantas de corte" (métricas dos treinos pré-EDA) corresponde à atual
  **Flores de corte**. "Plantas diversas" é outro grupo (plantas exceto flores de corte e árvores).
- Origem: o DOCX é uma **conversão de PDF para Word**. Por isso: não há estilos semânticos para o
  corpo (texto em `Normal` com `ind left=-15 right=60`), há um parágrafo vazio entre parágrafos,
  listas usam numeração própria (`numId` 1 a 5), e a renderização do Word não bate página a página
  com o PDF original. Essas peculiaridades são o padrão a preservar, não defeitos a corrigir.
- "Projeto técnico" apresentado ao Centro Universitário Dom Helder (Ciência da Computação, 2026).
  Autores: Daniel Nunes da Silva e Felipe Gurgel Araújo. Parceira: Floricultura Verde Perto.

## Estrutura (capítulos e seções)

| Cap. | Título | Observação |
| --- | --- | --- |
| — | RESUMO, Palavras-chave, SUMÁRIO | resumo inclui os resultados principais |
| 1 | INTRODUÇÃO | último parágrafo descreve o que cada capítulo traz |
| 2 | PROBLEMATIZAÇÃO (2.1 Situação Atual, 2.2 Situação Desejada) | situação desejada usa "poderá" de propósito |
| 3 | JUSTIFICATIVA | contribuições acadêmicas (i) e (ii) |
| 4 | OBJETIVOS (4.1 Geral, 4.2 Específicos) | objetivos no infinitivo |
| 5 | REFERENCIAL TEÓRICO | sem subseções |
| 6 | METODOLOGIA ADOTADA | 6.1 Metodologia de Desenvolvimento de Software · 6.2 Levantamento e Análise de Requisitos · 6.3 Ferramentas, Tecnologias e Ambientes de Desenvolvimento · **6.4 Preparação dos Dados e Modelagem Preditiva** · 6.5 Ferramentas de Modelagem · 6.6 Procedimentos de Testes e Validação |
| 7 | REQUISITOS DO SISTEMA | 7.1–7.5; Tabelas 1 (RF), 2 (RNF), 3 (atores); RN01–RN08 |
| 8 | MODELAGEM | 8.1–8.6; Figuras 1 a 5 (diagramas) |
| 9 | PROTOTIPAÇÃO | Figuras 6 a 12 (telas do protótipo React) |
| 10 | RESULTADOS | Tabela 4 (desempenho por unidade) |
| 11 | CRONOGRAMA DO PROJETO | Tabela 5 |
| — | REFERÊNCIAS | ABNT, ordem alfabética |

Capítulos 1 a 9 usam o estilo `Ttulo1` (numeração automática); seções usam `Ttulo2`. Os
capítulos **10, 11 e REFERÊNCIAS são parágrafos comuns em negrito**, com o número digitado, e
entram no sumário por entradas com `PAGEREF` para os bookmarks `_Toc900010`, `_Toc900011` e
`_Toc900012`. A seção 6.4 tem o bookmark `_Toc900001`.

## Decisões de escopo refletidas no artigo (e de onde vêm)

| Tema | Como o artigo apresenta | Fonte no repositório |
| --- | --- | --- |
| Entregável | previsão de demanda **diária**, horizonte de **14 dias**, com IC 95%; o sistema informa e a loja decide a compra | `docs/prediction/ADR-009`, `ADR-011` |
| Reposição L3 (validade, estoque de segurança, simulação de perda/ruptura) | **fora do artigo** (ADR-011). O CLAUDE.md ainda descreve L3; o artigo segue o ADR-011. Se a parceira reverter, mude o artigo inteiro de forma coerente | `ADR-011` §1, §5 |
| Arquitetura | hierárquica: L1 = SARIMAX por **unidade** (2 séries, venda de balcão); L2 = desagregação em cascata unidade → categoria → produto (participação móvel de 4–8 semanas × perfil de dia da semana; efeito de datas por categoria; fallback uniforme para produto com < 28 dias com venda ou < 8 vendas) | `ADR-011` §4, `01-pre_processing.md` §5.2 |
| Unidades | 3 empresas (CNPJ) → 2 unidades: Jardim Canadá (floricultura + garden center) e Itabirito | `ADR-011` §2 |
| Categorias | Grama, Flores de corte, Produtos de jardim; grupos do cliente (Plantas diversas, Insumos e acessórios) só na apresentação | `ADR-011` §3 |
| Encomendas | **em aberto**: a regra "linha > 5 × mediana diária" + teto p99 foi retirada em 2026-10-09 por não ter fonte publicada. O artigo ainda a descreve e precisa ser revisto | — |
| Modelo adotado | SARIMAX com log1p, m = 7, D = 0, d = 1; ordem (0,1,1)(0,0,1) nas duas lojas; exógenas: 6 dummies de dia da semana, `loja_fechada`, `abertura_excepcional`; previsão pontual = mediana | `04-treino_l1_por_loja.md` (ficha técnica) |
| Random Forest / MDI | **avaliação e seleção** de exógenas (não ponderação: um SARIMAX linear absorve a escala) | `03-enriquecimento_serie_crua.md` (ficha técnica) |
| Clima | avaliado e descartado (1,4% da importância; sem ganho) | doc 03 §3.3 |
| Validação | walk-forward, 26 janelas de 14 dias (mar/2025–fev/2026), ordem escolhida só com dados até 01/03/2025; MASE < 1 e cobertura do IC 95% ∈ [90%, 98%]; reportar erro relativo à naïve na mesma janela, janelas vencidas e largura do IC; MAPE/SMAPE só informativos; Ljung-Box e Shapiro-Wilk registrados sem bloquear | constituição, `CLAUDE.md`, doc 04 |
| Alertas | pico de demanda (previsão 7 dias ≥ 20% acima da média de 4 semanas) e risco de sobra (validade curta, demanda em queda); sem estoque atual | `openapi.yaml` (/alerts), `config.py` |
| Perfis | admin = gestora de compras (upload, retreino manual, tudo); viewer = gerente de operações (consulta, simulação, exportação) | `ADR-003`, `docs/uml/use_cases.md` |
| Agendamento | ajuste semanal (segunda, 02:00) e geração diária (03:00), APScheduler | `ADR-006`, `CLAUDE.md` |
| Stack | Python 3.11, statsmodels, scikit-learn, pandas/numpy, matplotlib (EDA); FastAPI + JWT/bcrypt, SQLite/SQLAlchemy, APScheduler, openpyxl/reportlab; React 18 + TypeScript + Recharts (MUI/Radix), cliente gerado do OpenAPI; Git/GitHub; pytest | `requirements.txt`, `app-react/package.json` |
| Banco | tabelas Usuario, Categoria, Produto, Modelo, Previsao, Log_Processamento, Historico_Retreino; base transacional em arquivo gerado pelo pipeline | `infrastructure/database.py`, `CLAUDE.md` (Modelo de Dados) |
| Frontend | telas: Início, Carregar Planilha, Conferir Dados, Previsão de Compras, Simular Promoções, Baixar Relatórios. A tela "Produtos para Repor" (estoque × mínimo) foi **removida** em 13/09/2026 e não pode voltar ao artigo | `app-react/src/app/App.tsx`, commit `78fc5fc` |

### Funcionalidades descritas como implementadas, mas ainda em esqueleto no código

Por instrução do usuário, o artigo apresenta a versão final do sistema, em nível conceitual, sem
inventar detalhes. Em 30/09/2026 eram esqueletos: `backend/domain/*`, `services/*`, routers além
de auth/health, `scheduler.py`, e a ligação do dashboard com a API (o React usa `mockData`).
Também entrou como funcionalidade a "quantidade de referência para disponibilidade" (quantil
superior da previsão), proposta no doc 04 §5 passo 2. Ao atualizar o artigo depois que essas
partes forem implementadas, confira se o texto continua correto e só então detalhe mais.

## Números usados no artigo

| Número | Valor | Fonte |
| --- | --- | --- |
| Registros (documento × produto) | 333.019 (327.677 após remover serviços/taxas) | `01-pre_processing.md` §3, §6 |
| Planilhas | 26 (jan/2024–fev/2026), 0 duplicatas | idem §3 |
| Produtos distintos | 5.166 | EDA §2.1 |
| Clientes / vendedores | ~2.500 (2.523 códigos) / 38 | base da Etapa 1 (`training_scripts/output/Base01.csv`) |
| Dias no período / produto típico vende em | 789 / 9 dias | EDA §2.5 |
| Produtos intermitentes ou lumpy | 99,3% dos classificáveis | EDA §2.5b |
| Séries por unidade com venda | ~82% dos dias | EDA §3.0 |
| 20 maiores produtos | 61,7% do volume | EDA §2.6 |
| Datas comemorativas (Flores de corte) | 1,7 a 5,0 × a média (Mulher, Mães, Namorados) | EDA §3.4 |
| Fator das datas no SARIMAX (ADR-019) | alta em Flores de corte (metade): −40 a −45% no erro da semana; queda de 26–31/12 nas outras séries (inteira): Grama de Itabirito 268% → 27% | doc 08 §5 e §9.3 |
| Separação por unidade | Itabirito −17% de MASE com modelo próprio; nenhuma categoria ganha ≥ 5% | EDA §3.11, ADR-011 §4 |
| Calendário (série total) | feriados ~4 mil → ~0; IC 79 mil → 13 mil; −9% de erro; janelas vencidas 19 → 22 | doc 03 |
| Importância RF | dia da semana 83,2%, feriado 15,2%, clima 1,4% | doc 03 (ficha) |
| Resultado final (Tabela 4) | MASE 0,58 / 0,58; MASE < 1 em 25 / 23 de 26; erro relativo 66% / 62%; vence 24 / 24 de 26; MAE 1.282 × 1.948 / 486 × 780; cobertura 91,2% / 93,7%; largura 5.463 / 2.255 (Jardim Canadá / Itabirito) | doc 04 (ficha) |
| Abertura excepcional (ITA) | erro 780 → 50 | doc 04 §3.4 |
| Lojas somadas × total | −16% de erro em relação à série crua | doc 04 §3.3 |
| Resíduos (A1 na série total) | Ljung-Box p = 0,69 / 0,48 (lags 7/14); Shapiro rejeita normalidade | doc 03 (ficha) |
| Limitações | encomendas 51,2% do volume e 70% do erro de Itabirito no ano de teste; mediana cobre 87,5% / 80,9% do balcão | doc 04 §4 |

## Figuras (localize pelo nome do desenho, não pelo arquivo de mídia)

| Figura | `wp:docPr name` | Conteúdo | Origem |
| --- | --- | --- | --- |
| logo | Picture 60 | capa | original |
| 1 | Picture 1859 | casos de uso | `diagramas/fig1_casos_de_uso.dot` |
| 2 | Picture 1909 | atividades | `diagramas/fig2_atividades.dot` |
| 3 | Picture 1949 | classes | `diagramas/fig3_classes.dot` |
| 4 | Picture 2000 | modelo de dados | `diagramas/fig4_modelo_de_dados.dot` |
| 5 | Picture 2064 | arquitetura lógica | `diagramas/fig5_arquitetura.dot` |
| 6 | Picture 2234 | tela Início | captura `/` |
| 7 | Picture 2236 | Carregar Planilha | captura `/importar` |
| 8 | Picture 2294 | validação pós-upload | captura `/importar` + upload |
| 9 | Picture 2296 | Conferir Dados | captura `/pre-visualizacao` |
| 10 | Picture 2343 | Previsão de Compras | captura `/previsao` |
| 11 | Picture 2394 | Simular Promoções | captura `/simulador` |
| 12 | Picture 2421 | Baixar Relatórios | captura `/exportar` |

As telas usam dados fictícios do protótipo; o Capítulo 9 diz isso explicitamente. Se uma tela
mudar no `app-react`, recapture todas para manter o menu lateral igual em todas as figuras.

## Referências

Acrescentadas na consolidação (todas citadas no texto): Bartezzaghi e Verganti (1995); Chen e Liu
(1993); Croston (1972); Fliedner (2001); Gross e Sohl (1990); Huber, Gossmann e Stuckenschmidt
(2017); Hyndman e Koehler (2006); Kalchschmidt, Verganti e Zotteri (2006); Pearson et al. (2016);
Syntetos, Boylan e Croston (2005); Teunter, Syntetos e Babai (2011); Zotteri e Kalchschmidt (2007).
Os dados bibliográficos vieram do antigo `ADR-012` (Referências; removido, está no histórico do git) e `01-pre_processing.md` §5.2, onde
estão os DOIs; não foram conferidos online na sessão.

**Pendência conhecida:** a entrada PAVLYSHENKO (2019), que já existia, repete o título do artigo
de Arunraj et al. e atribui a ela resultados (MAPE < 5%, redução de 18%) que precisam ser
verificados. Não foi alterada. Não reutilize esses números em texto novo sem confirmar a fonte.

Ainda disponíveis no repositório, não usadas no artigo: Kalchschmidt, Zotteri e Verganti (2003)
(conferir o texto completo antes de citar), Verganti (1997) (DOI não confirmado),
Bartezzaghi, Verganti e Zotteri (1999), Johnston, Boylan e Shale (2003), Olhager (2003),
Box e Tiao (1975), Babai, Boylan e Rostami-Tabar (2022).
