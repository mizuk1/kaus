# Comportamento do modelo H3 — arquivo vivo

Escopo: comportamento do MODELO que vale para QUALQUER produto (sintoma → ação), em termos
gerais (exemplos de categoria entre parênteses, nunca como regra). Fatos de ferramenta →
`CONHECIMENTO-COMFYUI.md`. Específico de categoria → `categorias\<categoria>.md`. Método =
nas skills (congeladas). Manutenção: `PROTOCOLO-MANUTENCAO.md`.

**Formato de toda entrada:** data · confiança ("1 amostra" = observação até confirmar em
outra campanha; promover ao confirmar) · evidência (1 linha).

## Orientação e quadro

- **Conteúdo sai rotacionado/deitado dentro do canvas vertical** (comando tipo "sujeitos
  frente a frente", "cena deitada"): regenerar com orientação explícita ("eye-level, upright
  vertical composition, level horizon, floor line horizontal") + seed nova. · 08/12/2026 ·
  1 amostra — evidência: cena "facing each other" saiu deitada; refação resolveu.
- **Cena fechada vira díptico (2 vistas empilhadas)** (ex.: interior de veículo): reforçar
  "one single continuous photograph, exactly one camera angle, no split screen" + seed nova. ·
  08/12/2026 · 1 amostra — 1 reforço bastou.
- **Folha dupla de referência sai como a PRÓPRIA FOLHA re-renderizada** (díptico de 2 painéis;
  intermitente): prompt ABRE definindo a foto-alvo ("A photorealistic vertical 4:5 photograph
  of …") e FECHA com a trava "one single continuous photograph, no panels, no split screen,
  no side-by-side, no white dividing line" + seed nova. · 09/12/2026 · 1 amostra — evidência:
  1/3 sem trava, 0/4 com trava; resolveu em 1 refação.

## Referências

- **Composição/layout espacial comandado pelas refs é IGNORADO no multi-ref 2-img** (comando
  de lado-a-lado sai como grade + elemento híbrido inventado, conteúdo das 2 refs presente).
  O modo pretendido do template é TRANSFERÊNCIA (elemento da `<Picture 2>` no sujeito da
  `<Picture 1>`). Não usar multi-ref p/ layout. · 09/12/2026 · 1 amostra.
- **Padrão de cenário (5 amostras)**: folha dupla cenário|produto no h3-edit = caminho PADRÃO
  (full-frame sem grade, produto fiel, DNA da ref de cenário aplicado, proporção controlável);
  DNA textual = reserva quando a ref de cenário não é utilizável. Multi-ref 2-img só p/
  fidelidade EXATA à cena — herda placa/texto da foto-fonte, copia o enquadramento e o
  aspecto segue a `<Picture 1>`. · 09/12/2026 · confirmado (2 campanhas: Lancamento-X1-
  Dez2026 — 5 amostras, teste A/B/C + refação v2 — e TESTE-GENERALIZACAO-RONALDINHO,
  generalização p/ calçado).
- **Full-frame multi-ref INFLA o elemento de marca ~2×** mesmo com instrução de tamanho
  explícita: o modelo ancora o TAMANHO do elemento na referência e ignora a instrução. Nunca
  usar p/ preservar tamanho/posição. · 08/12/2026 · confirmado (2 amostras, 1 campanha —
  Nov2026: ffix-01 e ffix-01-v2, seeds e refs distintas).
- **Parte do produto ausente na ref é "completada" com a versão mais popular do modelo**:
  a ficha declara a parte E o prompt a descreve mesmo fora do quadro ("never a …"); o QC
  confere a borda. · 09/12/2026 · 1 amostra — evidência: sola branca lisa inventada.
- **Ângulo comandado sai como a face OPOSTA do produto** (comando de deitar vira vista da
  face contrária): refação declarando a face VISÍVEL ("its X facing the camera") + negação
  da face oposta. · 09/12/2026 · 1 amostra — resolveu em 1 retry.
- **Ref de cenário com placa/texto identificável é herdado pelo resultado**: detectar e
  cobrir (ou recortar/descartar a ref) ANTES de usar. Técnica específica de cobertura fica
  no arquivo da categoria. · 09/12/2026 · 1 amostra, 1 campanha (Lancamento-X1-Dez2026 —
  placa coberta em folha de press; técnica em `categorias\veiculos.md`).

## Texto, glifos e microdetalhes

- **Instrução anti-glifo genérica é ignorada na 1ª tentativa** ("no readable text" / "free
  of letters" não basta em telas): UI garbled + glifos. AÇÃO VALIDADA: "screens off / dark
  blank screens" + "pure abstract gradient graphic, uniform soft glow" → telas apagadas. ·
  09/12/2026 · 1 amostra — evidência: telas saíram apagadas na refação.
- **Microtexto garbled persiste em zonas de microdetalhe** mesmo com "no readable text"
  (pequenos adesivos/selos, grafismos de superfície): não bloqueia quando invisível no
  tamanho de entrega (1080×1350) ou cai em zona coberta por tipografia — registrar ressalva
  no guia; retry só se cair em zona visível do produto. · 09/12/2026 · confirmado (2
  produtos, 2 campanhas: X1 — Lancamento-X1-Dez2026; R10 — TESTE-GENERALIZACAO-RONALDINHO).
