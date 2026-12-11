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
- **Cena fechada vira díptico (2 vistas empilhadas), e o díptico da folha dupla pode RECORRER em seeds seguidas do mesmo painel**: reforçar
  "one single continuous photograph, exactly one camera angle, no split screen" + seed nova; recorrendo 2× no mesmo painel
  de cenário, TROCAR o painel de cenário (ref derivada em luz coerente com o resto do post) em vez de insistir na seed. ·
  08–10/12/2026 · 2 amostras — evidências: cena "facing each other" saiu deitada (1 reforço bastou); POST-05 Dez2026,
  painel noturno s04 díptico 2/2, trocado por painel crepúsculo s02 → full-frame na 1ª.
- **Folha dupla de referência sai como a PRÓPRIA FOLHA re-renderizada** (díptico de 2 painéis;
  intermitente): prompt ABRE definindo a foto-alvo ("A photorealistic vertical 4:5 photograph
  of …") e FECHA com a trava "one single continuous photograph, no panels, no split screen,
  no side-by-side, no white dividing line" + seed nova. · 09/12/2026 · 1 amostra — evidência:
  1/3 sem trava, 0/4 com trava; resolveu em 1 refação.

## Referências

- **Multi-ref NÃO serve para layout com DOIS produtos branded**: no 2-img, comando de lado-a-lado é ignorado (grade + híbrido); no 4-img (EP43), o segundo produto SOME (insere 1 carro ou nenhum). O modo pretendido do template é TRANSFERÊNCIA (elemento da `<Picture 2>` no sujeito da `<Picture 1>`). Dois produtos juntos = folha ÚNICA de 3 células (cenário | produto A | produto B) no h3-edit, com regra de identidade POR CARRO no prompt ("each car keeps exactly its own emblems…, never merging") — insere os dois full-frame; emblema de tampa ainda pode sair garbled → inpaint PRESERVAR com foto real do emblema em vez de insistir na seed (comando de identidade forte melhora o corpo mas pode quebrar a composição). · 09–10/12/2026 · 1–2 amostras — evidências: POST-01 Nov2026 (2 jobs EP43 falharam, 2 folhas 3 células ok, 1 roundel corrigido por inpaint); composição ignorada em 2-img (POST-05 Dez2026).
- **Padrão de cenário (5 amostras)**: folha dupla cenário|produto no h3-edit = caminho PADRÃO
  (full-frame sem grade, produto fiel, DNA da ref aplicado, proporção controlável);
  DNA textual = reserva quando a ref de cenário não é utilizável; multi-ref só p/ fidelidade
  EXATA (herda placa/texto da foto-fonte, copia o enquadramento, aspecto segue a `<Picture 1>`). · 09/12/2026 · confirmado
  (Lancamento-X1-Dez2026 — 5 amostras + teste A/B/C; TESTE-GENERALIZACAO-RONALDINHO).
- **Ref de cenário única em ângulo único / arquitetura não convencional ALUCINA a cada re-render** (o modelo re-inventa o edifício card a card): gerar PRIMEIRO 3–4 **refs de cenário derivadas** do próprio cenário (h3-edit sobre a foto original, SEM produto, já em retrato 4:5, ângulos/composições distintas), QC contra a original e só então montar as folhas — o modelo "estende" a cena em vez de inventá-la. · 10/12/2026 · 1 amostra (POST-05 Dez2026, 8 cards regerados; fidelidade visivelmente melhor).
- **Ref de cenário com placa/texto identificável é herdado pelo resultado**: detectar e cobrir (ou recortar/descartar) ANTES de usar — técnica de cobertura no arquivo da categoria. · 09/12/2026 · 1 amostra (Lancamento-X1-Dez2026, placa coberta em folha de press).
- **Full-frame multi-ref INFLA o elemento de marca ~2×** mesmo com instrução de tamanho
  explícita: o modelo ancora o TAMANHO do elemento na referência e ignora a instrução. Nunca
  usar p/ preservar tamanho/posição. · 08/12/2026 · confirmado (2 amostras, 1 campanha —
  Nov2026: ffix-01 e ffix-01-v2, seeds e refs distintas).
- **EP43 multi-ref (4 imgs) com DOIS produtos branded na mesma cena IGNORA um deles** (insere 1 carro ou nenhum; o segundo produto some) — generaliza o 2-img. Dois produtos juntos = folha ÚNICA de 3 células (cenário | produto A | produto B) no h3-edit com regra de identidade POR CARRO no prompt — insere os dois full-frame. · 09–10/12/2026 · confirmado em 1 campanha (POST-01 Nov2026: 2 jobs EP43 falharam, 2 folhas 3 células ok).
- **Comando de identidade forte não impede glyph inventado no emblema** ("crisp roundel emblem" melhorou o corpo mas quebrou a composição — GLA cortada): composição e emblema competem no mesmo prompt; corrigir o emblema DEPOIS por inpaint em vez de insistir na seed. · 10/12/2026 · 1 amostra.
- **Parte do produto ausente na ref é "completada" com a versão mais popular do modelo**:
  a ficha declara a parte E o prompt a descreve mesmo fora do quadro ("never a …"); o QC
  confere a borda. · 09/12/2026 · 1 amostra — evidência: sola branca lisa inventada.
- **Ângulo comandado sai como a face OPOSTA do produto** (comando de deitar vira vista da
  face contrária): refação declarando a face VISÍVEL ("its X facing the camera") + negação
  da face oposta. · 09/12/2026 · 1 amostra — resolveu em 1 retry.
- **Ângulo comandado ancora no ângulo da REF quando ela mostra um ângulo próximo** (pedir
  perfil exato com ref quase-perfil → sai 3/4; 2 seeds seguidas): conseguir ref do ângulo
  exato ou aceitar o ângulo da ref com ressalva. · 09/12/2026 · 1 amostra — evidência:
  perfil lateral do Q3 (POST-05 Dez2026) saiu 3/4 traseiro em 2 tentativas.
- **Lettering/texto de CENA se PROPAGA**: (a) padrão de textura do cenário vira fileiras
  de glifos (painel perfurado → letras microscópicas) — comando explícito do padrão
  ("plain regular pattern of small round perforation holes, no writing") resolve EM VISTAS
  PRÓXIMAS/OBLÍQUAS e falha em VISTAS AMPLAS do mesmo painel (2/2 falhas na vista ampla,
  2/2 ok nas próximas); na vista ampla, recortar o painel para excluir a textura ou usar
  outra ref derivada; (b) wordmark da cena sai garbled — remoção full-frame preservando o
  emblema vizinho (manteve os 4 anéis ao lado); (c) lettering da cena aparece na
  SUPERFÍCIE do produto (wordmark vermelho no para-lama) — remoção full-frame
  "Change ONLY that region" em 1 passada. · 09/12/2026 · 1 amostra, 3 ocorrências no
  mesmo lote (POST-05 Dez2026).
- **Instrução anti-glifo genérica é ignorada na 1ª tentativa** ("no readable text" / "free
  of letters" não basta em telas): UI garbled + glifos. AÇÃO VALIDADA: "screens off / dark
  blank screens" + "pure abstract gradient graphic, uniform soft glow" → telas apagadas. ·
  09/12/2026 · 1 amostra — evidência: telas saíram apagadas na refação.
- **Microtexto garbled persiste em zonas de microdetalhe** (adesivos/selos pequenos, grafismos de superfície) mesmo com "no readable text": não bloqueia quando invisível no tamanho de entrega (1080×1350) ou cai em zona coberta por tipografia — registrar ressalva no guia; retry só se cair em zona visível do produto. · 09/12/2026 · confirmado (2 produtos, 2 campanhas: X1 — Lancamento-X1-Dez2026; R10 — TESTE-GENERALIZACAO-RONALDINHO).
