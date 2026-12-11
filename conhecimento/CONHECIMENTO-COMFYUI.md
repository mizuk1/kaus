# CONHECIMENTO-COMFYUI — arquivo vivo (ambiente e ferramentas)

Última manutenção: 09/12/2026 — reestruturação do conhecimento (arquivo movido para fora das skills).
Máquina: RTX 5070 12 GB, Easy Install `D:\ComfyUI-Easy-Install`.

**Escopo deste arquivo: SÓ fatos de instalação/ferramentas** (caminhos, workflows, slots, formato
de entrada/saída, comportamento de upload/validate/submit/job). Comportamento do MODELO H3 →
`comportamento-h3.md`. Específico de categoria → `categorias\<categoria>.md`. Método = nas skills
(congeladas). Manutenção: `PROTOCOLO-MANUTENCAO.md` (ler SÓ ao fechar a sessão).

## Tabela de decisão (sintoma/causa → ação validada)

| # | Situação | Ação validada | Origem |
|---|---|---|---|
| 1 | ComfyUI não está rodando | Background shell com a linha da seção Ambiente abaixo (`--port 8188`; não pede confirmação) | 08/12/2026 · 1 amostra |
| 2 | `comfy launch` do comfy-cli nesta instalação | ❌ REFUTADO — falha com `ModuleNotFoundError: filelock` (usa o Python do sistema, ignora o `python_embeded`). Não insistir; usar a linha 1 | 08/12/2026 |
| 3 | Colisão de nome no `input\` (edita a imagem ERRADA) | `upload_file` NÃO renomeia: `cloud_name` = nome do arquivo LOCAL — copie/renomeie o local p/ nome único c/ sufixo por execução, suba e CONFERA o `cloud_name`. Repetido c/ `overwrite:false` = ignora em silêncio (antigo FICA); `overwrite:true` sobrescreve | pré-08/12 · confirmado (2 amostras, 2 campanhas: falhas em Nov2026, colisão de nome observada em Dez2026) |
| 4 | Erro por Code Mode | `validate_workflow` com erro: `errors:[{node_id, field, code, message, hint, suggestions, valid_options, value, bound}]` (`unknown_enum_value`, `below_min`). Submit rejeitado = `run_workflow` lança erro genérico SEM `prompt_id` — validar antes de rodar. `job("error")` em job saudável → `error: null` | 09/12/2026 |
| 5 | Tamanho de saída do h3-edit (não há slot de aspecto) | Três nós de tamanho, funções distintas: `32.width`/`32.height` = área LATENTE (múltiplos de 32); `56.resize_type.megapixels` = resolução alvo em MP (modo padrão do esqueleto, ex. 9); `48.resize_type` = modo de ajuste FINAL — "megapixels" (padrão) ou "scale dimensions" p/ proporção EXATA (4:5 → 1792×2240 ≈ 4 MP; 3:4 → 1728×2304; o candidato 4:5 a ~9 MP seria 2688×3360 — NÃO TESTADO; sub-slots `48.resize_type.width`/`48.resize_type.height` só aparecem APÓS trocar o modo; crop "center") | 09/12/2026 · confirmado (2 campanhas — Lancamento-X1-Dez2026 e TESTE-GENERALIZACAO-RONALDINHO; 1728×2304 sem evidência nos resumos) |
| 6 | Inpaint: recorte ambíguo ALUCINA conteúdo dentro da máscara (superfície lisa + contexto curto); patch borrado/desbotado | Método e desfecho: skill `design-geracao-lote` (Inpaint — Limites/Correção) | 08/12/2026 |
| 7 | `run_workflow` do h3-edit rejeitado com caminho ABSOLUTO no slot de imagem (`45.image`) — "Error executing tool" sem `prompt_id` (validate não pega) | Slot de imagem aceita SÓ o nome do arquivo no `input\`: subir com `upload_file` e usar o `cloud_name` retornado | 09/12/2026 · 1 amostra — evidência: POST-05 Dez2026, 4/4 jobs falharam com caminho absoluto e 4/4 passaram com cloud_name |
| 8 | Imagem referenciada por `PixaromaLoadImageMini`/`LoadImageMask` INEXISTENTE no `input\` | Prompt REJEITADO na execução ("Failed to validate prompt ... Output will be ignored", ver `get_logs`) MAS `job("wait")` reporta "completed" e `fetch_outputs` devolve o TEMP `pixaroma_inpaint_source` (frame ORIGINAL) — parece sucesso e não é; `validate_workflow` NÃO pega. Ação: conferir a existência do arquivo em `input\` e o log antes de aceitar o resultado | 10/12/2026 · 1 amostra — evidência: POST-01 redo Nov2026, 3 runs de inpaint sem efeito até copiar o PNG para `input\` |

## Ambiente e caminhos (o ÚNICO lugar com caminhos de máquina)

Regra: **skills e agents NÃO citam caminhos de máquina** — tudo aqui. Ao migrar uma lição para
as skills, os caminhos ficam neste arquivo.

- ComfyUI (Easy Install em `D:\ComfyUI-Easy-Install`) não rodando → background shell:
  `& "D:\ComfyUI-Easy-Install\python_embeded\python.exe" -I -W ignore::FutureWarning "D:\ComfyUI-Easy-Install\ComfyUI\main.py" --windows-standalone-build --port 8188`
- Weights H3 já em `D:\ComfyUI-Easy-Install\ComfyUI\models\h3\` (unet/qwen3vl/vae) — nunca
  `download_model` sem confirmar.
- Workflows multi-ref locais (pacote EP43 do Easy Install,
  `ComfyUI\user\default\workflows\EP43 Workflows\MiniMax H3 Image\`):
  `5. MiniMax H3 Image - Combine Different Elements.json` (4 fotos) e
  `4. MiniMax H3 Image - Combine Two Pictures.json` (2 fotos).
  Endereços de slot: somente na skill `design-geracao-lote` (seções Code Mode e Produto real).
- Workflows-fonte da campanha ativa (padrão da mestre: `<campanha>\_scripts-geracao\`):
  t2i → `h3-t2i.json` (slots: `23.replace`, `23.seed`, `14.aspect_ratio`="3:4 (Portrait
  Standard)", `14.megapixels`=9, `9.filename_prefix`) · edit → `h3-edit.json` (slots:
  `45.image`, `43.value`, `38.seed`, `56.resize_type.megapixels`=9, `9.filename_prefix`).
- Inpaint grafo API: esqueletos validados ficam nos scripts da campanha que os usou
  (`fix-glyph-card-01-p4.json` sem ref / `fix-emblema-card-01-inpaint.json` com ref). Máscara
  PNG "L" no tamanho EXATO da fonte, canal "red" no `LoadImageMask`; elipse folgada,
  `mask_grow 8, mask_blur 4, softness 16/96`.
- Performance: fila serial, ~1 min/img em ~9 MP (modelo já carregado); 1 geração por vez.
  h3-edit com folha única @4 MP (teste A/B/C, Lancamento-X1-Dez2026): folha dupla
  cenário|produto ≈134 s · folha do produto + DNA textual ≈129 s.

## Pendências abertas

- Veredito de `job("error")` num job que FALHOU NA EXECUÇÃO: não provocável sem custo — todo
  input numérico tem min/max no catálogo (validate pega antes) e submit rejeitado não gera
  `prompt_id`. Observar na primeira falha real do dia a dia e registrar aqui.
