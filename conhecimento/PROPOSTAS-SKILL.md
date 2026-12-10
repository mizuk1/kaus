# PROPOSTAS-SKILL — propostas de mudança de MÉTODO (o usuário decide)

O agente NUNCA edita skills. Proposta registrada aqui com: problema · evidência · mudança
sugerida · impacto. O usuário decide; mudanças aprovadas são aplicadas fora da sessão de uso.

## Propostas abertas

### 1. `design-geracao-lote` — Inpaint, "Limites comprovados": alinhar o desfecho
- **Problema:** a linha final ("Nesses casos: mudar de método") mantém meio ciclo — inpaint
  falha → trocar de método → o método alternativo (full-frame multi-ref) infla o elemento ~2×.
- **Evidência:** comportamento-h3 (multi-ref infla ~2×, confirmado); desfecho único já
  aplicado na seção Correção em 09/12/2026 ("entregar SEM o elemento e aplicar no Photoshop").
- **Mudança sugerida:** substituir por "Nesses casos: encerrar pelo desfecho único da seção
  Correção (entregar sem o elemento de marca + Photoshop)."
- **Impacto:** baixo; remove a última porta de entrada do ciclo.

### 2. `design-geracao-lote` — QC de conjunto (item a): redação neutra de partes
- **Problema:** a lista de partes que definem o produto ("rodas/cor/acabamento/embalagem/
  rótulo/logo") é inclinada a veículo; para outras categorias as partes definidoras diferem
  (ex.: sola/logo/elementos pendurados em calçados).
- **Evidência:** `conhecimento\categorias\calcados.md` (vieses da categoria registrados).
- **Mudança sugerida:** reescrever como "as partes que definem o produto NESTA categoria
  (consulte o arquivo da categoria em conhecimento\categorias\)".
- **Impacto:** baixo; evita esquecer partes definidoras de categorias não-veículo.

### 3. `design-direcao-arte` — Etapa 3: permitir ref de cenário com texto coberto
- **Problema:** os critérios de aceite exigem ref "sem texto/marcas alheias", mas a prática
  validada permite REPARAR uma ref útil cobrindo placa/texto localmente antes de subir.
- **Evidência:** técnica validada em `conhecimento\categorias\veiculos.md` (cobertura de
  placa; limpeza de overlays) · 09/12/2026 · 1 amostra.
- **Mudança sugerida:** acrescentar "ref com texto/placa identificável é aceita SE reparada
  localmente antes do upload; registre o reparo no plano".
- **Impacto:** médio; aumenta o estoque de refs de cenário utilizáveis sem contato do modelo.

### 4. `minimaxh3-image-generate` — ponteiro quebrado pelo movimento do arquivo vivo
- **Problema:** o corpo cita `design-geracao-lote\CONHECIMENTO-COMFYUI.md` (seção Ambiente),
  que foi movida para `conhecimento\CONHECIMENTO-COMFYUI.md`.
- **Evidência:** verificação de ponteiros da reestruturação de 09/12/2026.
- **Mudança sugerida:** trocar a citação por `conhecimento\CONHECIMENTO-COMFYUI.md`
  (seção Ambiente).
- **Impacto:** nulo em conteúdo; só resolve o ponteiro.

## Propostas resolvidas

(nenhuma)
