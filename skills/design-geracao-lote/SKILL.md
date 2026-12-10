---
name: design-geracao-lote
description: Gerar todas as imagens de um kit de design em lote via comfy-mcp chamado por Code Mode (`execute`, ComfyUI local desta máquina, templates MiniMax-H3-Image) — fila com run_workflow(wait=false) + job(action="wait") + fetch_outputs num único programa JS, tamanhos padrão, seeds, verificação e regeneração de falhas, sem tempo ocioso. Use quando houver uma lista de imagens para gerar para uma campanha/kit (após o plano visual). Nunca use APIs de imagem.
---

# Geração em lote — ComfyUI local via comfy-mcp, sem tempo ocioso

Transformar a lista do `PLANO-VISUAL.md` em todos os PNGs. Regras: **só local** (nunca API);
**fila inteira submetida antes de esperar qualquer job**; **produto real = geração com
referência** (t2i puro inventa produto genérico "sem a marca").

## Estado da arte (ler antes, atualizar depois)

`conhecimento\CONHECIMENTO-COMFYUI.md` (pasta `conhecimento\`, AO LADO da pasta das skills):
tabela de decisão sintoma→ação, refutações, caminhos da máquina. Consulte
`conhecimento\comportamento-h3.md` antes de gerar e ao diagnosticar falhas (comportamento do
modelo vale para qualquer produto). **Ler antes de gerar; atualizar ao fechar a sessão**
(protocolo: `conhecimento\PROTOCOLO-MANUTENCAO.md`). Em divergência de detalhe prático, o
arquivo vivo vence sobre esta skill.

## Pré-checagem (nesta ordem)

1. `server_info` — ComfyUI rodando (`server.running`)? Não → lançar em background shell com a
   linha de lançamento registrada no arquivo vivo (seção Ambiente). O `comfy launch` do
   comfy-cli **FALHA** nesta instalação (`ModuleNotFoundError: filelock` — ele usa o Python do
   sistema); não insistir, não usar `launch_comfyui`.
2. `system_stats` — VRAM (12 GB nesta máquina): **1 geração por vez**, ~9 MP. Apertada →
   `free_memory` e re-ler.
3. Pesos H3 já instalados (caminho na seção Ambiente do arquivo vivo) — **NUNCA
   `download_model` sem confirmar com o usuário.**
4. Categoria do produto: leia `conhecimento\categorias\_indice.md`, escolha/crie a categoria
   e leia o arquivo ANTES do plano — aplique os cuidados na geração e no QC.

## Code Mode (1ª opção SEMPRE)

Todo o fluxo em **UM programa `execute`**: `tools["comfy-mcp"].<tool>(...)`, `await`/
`Promise.allSettled`, retornando só um resumo compacto (prompt_id, arquivo, erro). Payloads
completos ficam dentro do runtime. MCP direta = fallback só para debug de uma chamada.
Nota: `set_workflow_slot` usa o parâmetro **`overrides`** (não "slots") e aceita objetos
`{address, value}` — o tipo do valor é preservado; `stdout: false` grava (o retorno traz
`applied` + o caminho gravado); `stdout: true` (padrão) só devolve o JSON. VALIDADO 09/12/2026.
**Na PRIMEIRA falha real de execução** (status ≠ `completed`), registre no CONHECIMENTO-COMFYUI
o formato do veredito de `job(action:"error")` — hoje: não observado.
**Nunca operar no template-fonte da campanha**: antes do primeiro `set_workflow_slot
(stdout: false)`, copie-o (shell `Copy-Item`) para `_work\<nome>.job.json` e use só a cópia —
o job captura o workflow no submit, então a cópia serve a fila inteira.

### Esqueleto validado de `execute` (copie; troque só a lista de jobs)

```js
// PRÉ: shell Copy-Item <WF_FONTE> <WF_TRABALHO> — caminhos no CONHECIMENTO-COMFYUI (Ambiente)
const C = tools["comfy-mcp"];
const WF_FONTE = "<campanha>/_scripts-geracao/h3-t2i.json";      // do arquivo vivo — NUNCA gravar aqui
const WF_TRABALHO = "<campanha>/_scripts-geracao/_work/job.json"; // a cópia de trabalho
const OUT = "<campanha>";
const jobs = [/* do PLANO-VISUAL: {prompt, seed, prefix, aspect, mp} */];
if (!(await C.server_info()).server?.running) return { erro: "ComfyUI parado (linha de lançamento no arquivo vivo)" };
const ids = [];
for (const j of jobs) { // 1. SUBMETER TODA a fila — isolamento TOTAL por job
  try {
    await C.set_workflow_slot({ workflow_path: WF_TRABALHO, stdout: false, overrides: [
      { address: "23.replace", value: j.prompt },   // endereços do arquivo vivo /
      { address: "23.seed", value: j.seed },        // list_workflow_slots — NUNCA assumir
      { address: "9.filename_prefix", value: j.prefix },
      { address: "14.aspect_ratio", value: j.aspect ?? "3:4 (Portrait Standard)" }, // SEMPRE todos:
      { address: "14.megapixels", value: j.mp ?? 9 } // nunca confiar no valor residual do template
    ] });
    const v = await C.validate_workflow({ workflow_path: WF_TRABALHO });
    if (!v.valid) { ids.push({ ...j, status: "validate-reprovado", erro: v.errors?.map(e => e.node_id + ":" + e.code) }); continue; }
    let r;
    try { r = await C.run_workflow({ workflow_path: WF_TRABALHO, wait: false }); }
    catch (e) { ids.push({ ...j, status: "rejeitado-no-submit", erro: "sem prompt_id — conferir validate" }); continue; }
    ids.push({ ...j, status: "submetido", prompt_id: r.prompt_id });
  } catch (e) { ids.push({ ...j, status: "falha-local", erro: String(e?.message ?? e).slice(0, 120) }); }
}
const resumo = [];
for (const k of ids.filter(x => x.prompt_id)) { // 2. coletar em laços curtos
  try {
    let w = await C.job({ action: "wait", prompt_id: k.prompt_id, timeout_seconds: 25 });
    while (w?.timed_out) w = await C.job({ action: "wait", prompt_id: k.prompt_id, timeout_seconds: 25 });
    const st = typeof w.status === "string" ? w.status : w.status?.status;
    if (st !== "completed") { // falha de execução: buscar veredito (shape ainda não observado)
      resumo.push({ ...k, status: "falhou", erro: (await C.job({ action: "error", prompt_id: k.prompt_id })).error });
      continue;
    }
    resumo.push({ ...k, status: "ok", png: (await C.fetch_outputs({ prompt_id: k.prompt_id, out_dir: k.out ?? OUT })).files?.map(f => f.path) });
  } catch (e) { resumo.push({ ...k, status: "timeout-coleta", erro: String(e?.message ?? e).slice(0, 120) }); }
}
return { resumo }; // só o resumo volta ao modelo; payloads ficam no runtime
```

### Esqueleto modo ref (multi-ref; MESMAS regras de isolamento e cópia `_work\` do t2i)

```js
// PRÉ: Copy-Item do workflow multi-ref (nomes no arquivo vivo) → _work\; refs uploadadas ANTES
const C = tools["comfy-mcp"];
const up = await C.upload_file({ paths: [/* caminhos ABSOLUTOS das refs */], overwrite: false });
const nomes = up.uploads.map(u => u.cloud_name); // nomes no input\ — ÚNICOS (repetido = ignora em silêncio)
const jobs = [/* {prompt, seed, mp} — prompt do tipo transferência: "o sujeito da <Picture 1>
//   agora usa/tem o X da <Picture 2>"; o RESULTADO TOMA A FORMA da <Picture 1> (doc do template) */];
// Submissão e coleta IDÊNTICAS ao esqueleto t2i acima (try/catch por job, waits curtos),
// com estes overrides no lugar dos do t2i:
//   2 imagens:  [{ address: "4.image", value: nomes[0] },    // <Picture 1> = SUJEITO
//                { address: "5.image", value: nomes[1] },    // <Picture 2> = elemento a transferir
//                { address: "11.prompt", value: j.prompt },
//                { address: "13.seed", value: j.seed },
//                { address: "8.megapixels", value: j.mp ?? 8 }] // 16=demo; 4–8 rápidos
//   4 imagens:  4/5/6/7.image · prompt 13.prompt · seed 15.seed · tamanho 10.megapixels
// Coleta: 3 saídas — _000/_001 = TEMP do comparador (NÃO entregáveis); _002 = output real.
// SEM slot de filename_prefix: o save usa prefixo fixo por data (fetch_outputs renomeia por prompt_id).
```

## Mapa do motor

| Modo | Template/caminho |
|---|---|
| `t2i` | template `image_minimax_h3_image_t2i` |
| `i2i` (1 imagem) | template `image_minimax_h3_image_edit` — fonte como `<Picture 1>` |
| `ref` (2–16 fotos) | grafos API multi-ref ou folha única (seção Produto real) |

O atalho `generate_image(prompt)` **falhou nesta instalação** (template pede checkpoint
inexistente) — caminho padrão = templates H3 acima.

## Fluxo por template (fila)

Para CADA job: `set_workflow_slot` (prompt/seed/tamanho/`filename_prefix`, **SEMPRE
`stdout: false`** — o default imprime o JSON e não grava) → `validate_workflow` (`valid: true`)
→ `run_workflow(wait=false)` (anote o `prompt_id`; o job captura o workflow no submit, então o
MESMO arquivo serve toda a fila) → depois `job(action="status"/"wait", prompt_id)` +
`fetch_outputs(out_dir=<campanha>)`.
- `fetch_template`: leia OBRIGATORIAMENTE o `local_check`. `{"checked":true,"runnable":false}`
  com erro de `unet_name` = só o caminho do modelo (corrigir com prefixo `h3\` conforme o
  "closest:" do erro). **NÃO** "resolver" com `update_comfyui` (Easy Install usa Python
  embutido que o comfy-cli não gerencia — só com pedido explícito do usuário).
- Fila "zumbi": `job(queue)` lista concluídos de sessões antigas (lê state-file, não a fila
  viva) — confirme com `GET /queue` (`queue_running`/`queue_pending`).
- Identificar slots: `list_workflow_slots` (endereços mudam entre versões — nunca edite o JSON
  à mão; NUNCA edite/assuma endereços).

## Tamanhos padrão (área segura ≤ ~12 MP com 12 GB)

| Material | Alvo | Proporção |
|---|---|---|
| Fundo de card (feed) | ~2688×3360 | 4:5 (enum do template H3 NÃO tem 4:5 → gerar 3:4 ~9 MP, ajuste fino no Photoshop) |
| Fundo de story | ~2880×5120 | 9:16 |
| Selo promocional | 2048×2048 | 1:1, fundo branco puro (canal do recorte) |
| Foto de produto | ~3360×5040 ou ~5024×3360 | — |

4:5 exato é possível no h3-edit via slots de dimensão (formato de saída do h3-edit no arquivo
vivo `CONHECIMENTO-COMFYUI.md`); no t2i o enum não tem 4:5 → gerar 3:4 e ajuste fino no
Photoshop.

## Produto real (regra 9 da mestre)

1. **Referências ANTES do lote** — 4–10 fotos reais do produto EXATO em
   `_mockups-<marca>\assets\refs\<produto>\` (`ref-principal.png`, `ref-uso.png`,
   `ref-detalhe.png`…). Sem a pasta, o lote não começa. Ângulo/vista faltando NÃO se
   improvisa em t2i: usa as refs mais próximas e o prompt comanda o ângulo/cena.
2. **Caminhos (ordem de preferência) — testado 09/12/2026 (1 amostra por caminho @4MP, seed única; confiança baixa):**
   - **Folha dupla cenário|produto** (h3-edit; `<Picture 1>` = grade 2 células montada localmente
     — PIL, linha fina branca — esquerda a REF DE CENÁRIO do moodboard, direita o produto;
     prompt: "insert the exact product shown in the right panel into the scene of the left
     panel, full-frame, no grid"): PADRÃO quando há ref de cenário utilizável. Full-frame sem
     grade, identidade preservada, DNA da ref aplicado, enquadramento próprio (não copia a
     ref). Comandos de acabamento/identificação ficam no arquivo da categoria. **Trava obrigatória
      (item f da direção de arte):** o prompt ABRE definindo a foto-alvo ("A photorealistic
      vertical 4:5 photograph of …") e FECHA com "one single continuous photograph, no
      panels, no split screen, no side-by-side, no white dividing line" — sair como díptico
      (folha re-renderizada) é falha intermitente conhecida (ver `conhecimento\comportamento-h3.md`).
   - **Foto única / folha do produto + DNA textual** (h3-edit; `<Picture 1>` = foto do ângulo
     pedido ou grade 2×2 do produto; cena descrita pelo TEXTO a partir da Ficha de DNA): quando
     a ref de cenário não for utilizável (texto/rostos/marcas alheias) ou não houver.
     Preserva identidade + aplica a cena (134/129 s).
   - **Grafo multi-ref local** (o de 4 e o de 2 imagens; endereços no esqueleto acima): apenas quando a fidelidade fotográfica EXATA à cena importar — com o
     CENÁRIO na `<Picture 1>` e o produto na `<Picture 2>` ele INSERE o produto na cena
     (não reproduz verbatim), MAS herda textos/impressões da foto-fonte do produto (etiquetas,
     códigos), copia o
     enquadramento quase idêntico da ref e o aspecto segue a `<Picture 1>`. Para transferência
     de elemento ("o sujeito da <Picture 1> agora usa/tem o X da <Picture 2>"), inalterado.
     Upload: `upload_file(paths=[refs])` → slots com os NOMES uploadados → `<Picture 1..N>` na
     ordem dos slots. Logo da marca = ÚLTIMA imagem (regra 10).
   - `image_p_h3_image_edit` (até 9 refs): exige baixar modelos de vários GB (`download_model`)
     — só com confirmação do usuário.
3. Upload: `upload_file` NÃO renomeia — o `cloud_name` é o nome do arquivo LOCAL. Copie/
   renomeie o local para nome único com sufixo por execução
   (`ref-<produto>-<angulo>-<hash8>.jpg`), suba e CONFERA o `cloud_name` retornado. Repetido
   com `overwrite:false` = ignora em silêncio (o antigo FICA = edita a imagem ERRADA).
4. QC obrigatório contra a ref real (seção QC).

## Selo promocional — PNG RGBA transparente

1. Prompt: sticker/badge flat, forma escultural, cor da marca em hex, relevo 3D sutil,
   **"centered on a pure solid white background with generous empty margin on all sides, no
   text, no lettering, no watermark"**. 1:1, ~4 MP. Tipografia da promoção = Photoshop (nunca
   na imagem; centro do selo com área p/ texto).
2. Recorte local: `recortar-selo.py`, script que acompanha ESTA skill (pasta `scripts/`;
   chame pelo caminho absoluto da base da skill): flood fill dos
   cantos, threshold ≥245 — preserva brancos INTERNOS do selo.
3. QC: PNG sobre xadrez — silhueta inteira transparente, borda limpa sem franjas, sem ilhas.
4. Entrega: `SELOS\selo-<promo>.png` (RGBA). O PNG com fundo é insumo interno, fora da entrega.

## Inpaint com máscara (grafo API)

- **Formato API OBRIGATÓRIO** — a conversão UI→API derruba o link `mask` do
  `PixaromaInpaintCrop` (sintoma: a imagem INTEIRA re-renderizada). Esqueleto grafo API
  validado: reutilizar o do último uso (fica nos scripts da campanha ativa; nomes na seção
  Ambiente do arquivo vivo).
- Máscara: PNG "L" no tamanho EXATO da fonte (arredonda p/ múltiplo de 32 — confira o tamanho
  real), branco = área, elipse folgada sem tocar vizinhos; escrita direta no `input\` (host) ou
  upload; `LoadImageMask` canal "red" → input `"mask"` do crop.
- Slots: `4.image` = nome do arquivo no input (upload antes); prompt descreve SÓ o que o
  recorte mostra (`<Picture 1>` = o recorte; p/ remover, diga o que fica no lugar); foto real
  do emblema em `images.image_1` (`<Picture 2>`); KSampler 6 steps/cfg 1; Stitch softness 96
  "from crop".
- QC: fora da máscara diff < 1% (pixel a pixel igual), dentro > 5%. Máscara vazia/não wired =
  frame inteiro muda (80–90% dos pixels).
- Saída do save: `_000`=original, **`_001`=stitch real** (OPOSTO do grafo full-frame!).
- Limites comprovados: recorte ambíguo (superfície lisa + contexto curto) →
  alucina conteúdo dentro da máscara; máscara pequena → patch borrado/desbotado (roundtrip
  amacia o tom) e máscara maior NÃO resolve. Nesses casos: mudar de método (seção abaixo /
  tabela viva).

## Correção de elemento de marca — DECISÃO POR OBJETIVO

- **PRESERVAR posição/tamanho** (corrigir emblema existente) → inpaint acima + foto real do
  emblema em `images.image_1` — o stitch trava posição/tamanho.
- **REMOVER elemento** (badge/lettering/glyph inventado) → **full-frame no workflow de edição**
  (template edit; slots na seção Ambiente do arquivo vivo), prompt
  de remoção ("remove ... render the same smooth glossy painted metal... Change ONLY the X
  region") + seed nova, direto — sem tentar inpaint (falha em remoção). No save
  de 3 arquivos: `_000`=original, `_001`=stitch conservador (pode MANTER o defeito),
  **`_002`=re-render completo = resultado correto**.
- **NUNCA full-frame multi-ref para preservar tamanho**: INFLA o elemento ~1,8–2× mesmo com
  "the same size and position" explícito — o modelo ancora o TAMANHO do elemento na
  referência e ignora a instrução de tamanho.
- **One-shot multi-ref** (várias marcas na mesma imagem): imagem em `images.image_1`
  (`<Picture 1>`) + UMA FOTO REAL POR MARCA em `images.image_2..N`, PLACEMENT EXPLÍCITO por
  elemento ("the round emblem of <marca 1> centered on the hood front edge exactly as in <Picture 2>"),
  "Change ONLY the badge/logo/emblem regions", "No text or lettering anywhere", seed nova →
  re-ZOOM + diff fora das regiões. Válido para remoção e troca de fundo; não garante tamanho.
- **DESEFECHO ÚNICO (fecha o ciclo):** se nem o inpaint nem o full-frame resolvem
  preservando tamanho/posição sem inflar ou alucinar o elemento → ENTREGAR SEM o elemento de
  marca e aplicar no Photoshop. Não insistir em trocas de método: full-frame multi-ref infla
  o elemento. Comparação de tamanho só com crops normalizados (mesma fração da imagem →
  mesmo tamanho).

## QC de detalhes (obrigatório, imagem por imagem)

1. **Amplie as zonas de detalhe** (crop local, zoom): todo emblema/badge/logo/wordmark,
   qualquer texto ou tela, **acabamento (fosco/brilhante — confronte com a ref), cores de
   partes** e qualquer marca gráfica pequena.
   Itens fixos adicionais do checklist: **enquadramento** e **acabamento declarado na
   ficha do produto** (o descrito no PLANO-VISUAL repetido em todo prompt; confronte a
   imagem gerada com ele e com a foto real). Enquadramento vale para cards HERÓI
   (produto inteiro no quadro, ~45–60% da largura, sem corte lateral); cards de
   DETALHE/MACRO podem cortar, mas o detalhe-alvo deve estar declarado no plano —
   no QC, confirme que o corte mostra o detalhe declarado.
2. **Confronte com a FOTO REAL** (`assets\refs\`): tipo, tamanho, posição — nunca presuma (o
   produto pode ter um selo pequeno numa borda ALÉM do elemento principal — só a foto real
   mostra). O erro é invisível em full view; verifique também deformação/"derretimento" de
   elementos.
3. Achou erro → correção por objetivo (seção acima) → re-ZOOM + diff antes de aplicar
   (superfície lisa não pede ref). Persistindo → entregar SEM a marca, logo no Photoshop.
4. Só após o QC completo copiar para a entrega; originais com defeito em backup
   (`assets\...\_originais-*\` até o cliente aprovar).

### QC de CONJUNTO (todos os cards do post juntos; itens a–c do checklist da direção de arte)

- **a) Continuidade do produto entre cards — TABELA com coluna "acabamento de cada
  parte-chave por card"**: para cada parte que define o produto (ex.: emblema/logo,
  textura do material, acabamento do componente de destaque — cromo, sola, rodas),
  uma linha; uma coluna POR CARD + coluna "foto real". Compara CADA card com a foto
  real E os cards ENTRE SI. Divergência entre cards = defeito MODERADO, mesmo com cada
  card isolado ok; corrigir o card divergente.
- **b) Geometria e física**: oclusão, escala, sombras coerentes com a luz declarada,
  reflexos pertencentes ao piso; nada visível através de superfície opaca.
- **c) Ref de cenário repetida**: elementos reconhecíveis da ref que reaparecem em vários
  cards devem ter sido listados no plano como continuidade — senão, trocar/refazer crop.

## Falhas clássicas do H3 (regenere com o ajuste)

- Prompt nomeia "espaços de texto" (headline/label/title/overlay/bottom bar) → gibberish mesmo
  com "no text" → descreva a área como superfície limpa ("clean open sky", "smooth floor") +
  seed nova.
- Conteúdo ROTACIONADO/deitado no canvas vertical (ex.: "subjects facing each other") →
  orientação explícita ("eye-level, upright vertical composition, level horizon, floor line
  horizontal") + seed nova.
- Telas/glifos: letras ou CJK em displays → "screens completely free of letters, numbers and
  characters of any alphabet" + "simple abstract gradient graphic" (PODE falhar mesmo assim —
  glifo em telas: ver `conhecimento\comportamento-h3.md`).
- Lettering/selo inventado na superfície do produto → "completely plain smooth surface, no
  lettering, no badges, no emblems" (cuidados por categoria: `conhecimento\categorias\`).
- Produto real irreconhecível → t2i puro ou ref não entrou no job → refazer com ref + `<Picture N>` correto.
- Marca ERRADA/trocada (2 produtos brandidos) → one-shot multi-ref (seção QC); prevenção:
  placement explícito de cada elemento de marca no prompt de geração.
- Logo distorcida/inventada → logo oficial na folha (última célula) ou sem logo (Photoshop).

## Economia e higiene

- Fila serial ~1 min/img (~9 MP; carga do modelo na 1ª do lote). Ordem: submeter TODOS → QC
  em zoom dos concluídos + guia em paralelo → só então esperar/coletar cada job.
- 2 variantes do mesmo fundo: `vary_workflow(slots=[{"address": <seed>, "values": [s1, s2]}],
  out_dir=<campanha>\_scripts-geracao)` — SÓ escreve os JSONs (`<stem>_000.json`,
  `<stem>_001.json`; NÃO gera imagem): cada variante ainda passa por `validate_workflow` →
  `run_workflow(wait:false)` → waits → `fetch_outputs`. Escolha antes de fechar o card.
- `fetch_outputs(out_dir=<campanha>)` → renomear para o nome FINAL (`POST-NN-nome\card-NN.png`
  / `SELOS\selo-<promo>.png`), sem acento em caminhos, sem sobrescrever validados.
- Workflows fetchados e folhas de ref ficam em `<campanha>\_scripts-geracao\` (histórico, não
  deletar). Resumo da sessão em `RESUMO-SESSAO-*.md` (log bruto — lições generalizáveis migram
  para o arquivo vivo).
- Construção de prompt: `minimaxh3-image-t2i-prompting` / `minimaxh3-image-edit-prompting`.
  Dúvida de flags/slots em runtime: `list_workflow_slots` + `validate_workflow`.
