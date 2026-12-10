# PROPOSTAS-SKILL — propostas de mudança de MÉTODO (o usuário decide)

O agente NUNCA edita skills. Proposta registrada aqui com: problema · evidência · mudança
sugerida · impacto. O usuário decide; mudanças aprovadas são aplicadas fora da sessão de uso.

## Propostas abertas

(nenhuma)

## Propostas resolvidas

### 1. `design-geracao-lote` — Inpaint, "Limites comprovados": alinhar o desfecho ✅ aplicada 09/12/2026
- **Problema:** a linha final ("Nesses casos: mudar de método") mantinha meio ciclo — inpaint
  falha → trocar de método → o método alternativo (full-frame multi-ref) infla o elemento ~2×.
- **Evidência:** comportamento-h3 (multi-ref infla ~2×, confirmado); desfecho único já aplicado
  na seção Correção ("entregar SEM o elemento e aplicar no Photoshop").
- **Mudança:** encerrar por "Nesses casos: encerrar pelo desfecho único da seção Correção
  (entregar sem o elemento de marca + Photoshop)."

### 2. `design-geracao-lote` — QC de conjunto (item a): redação neutra de partes ✅ aplicada 09/12/2026
- **Problema:** a lista de partes que definem o produto ("rodas/cor/acabamento/embalagem/
  rótulo/logo") era inclinada a veículo; para outras categorias as partes definidoras diferem.
- **Evidência:** `conhecimento\categorias\calcados.md` (vieses da categoria registrados).
- **Mudança:** reescrito como "as partes que definem o produto NESTA categoria (consulte o
  arquivo da categoria em `conhecimento\categorias\`)".

### 3. `design-direcao-arte` — Etapa 3: permitir ref de cenário com texto coberto ✅ aplicada 09/12/2026
- **Problema:** os critérios de aceite exigiam ref "sem texto/marcas alheias", mas a prática
  validada permite REPARAR uma ref útil cobrindo placa/texto localmente antes de subir.
- **Evidência:** técnica validada em `conhecimento\categorias\veiculos.md` (cobertura de
  placa; limpeza de overlays) · 09/12/2026 · 1 amostra.
- **Mudança:** "ref com texto/placa identificável é aceita SE coberta localmente antes do
  upload; registre o reparo no plano e confira resíduo no resultado".

### 4. `minimaxh3-image-generate` — ponteiro quebrado pelo movimento do arquivo vivo ✅ aplicada 09/12/2026
- **Problema:** o corpo citava `design-geracao-lote\CONHECIMENTO-COMFYUI.md` (seção Ambiente),
  que foi movida para `conhecimento\CONHECIMENTO-COMFYUI.md`.
- **Evidência:** verificação de ponteiros da reestruturação de 09/12/2026.
- **Mudança:** citação trocada por `conhecimento\CONHECIMENTO-COMFYUI.md` (seção Ambiente).
