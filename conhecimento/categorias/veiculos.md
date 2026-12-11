# Categoria: veículos (carros e motos)

Ler ANTES do plano quando o produto for veículo. Os cuidados valem também para geração e QC.
Fatos de ferramenta (workflows, slots, formatos) ficam no `..\CONHECIMENTO-COMFYUI.md`;
comportamento geral do modelo no `..\comportamento-h3.md`.

## Roteiro de ângulos

- **Exterior:** 3/4 dianteiro (capa), perfil lateral, 3/4 traseiro com lanternas acesas, frontal.
- **Interior:** painel + multimídia, volante/cluster, bancos, porta-malas, iluminação noturna.
- **Detalhe exclusivo:** rodas, grade, farol, emblema, pacote esportivo, acabamento.

## O que as refs devem mostrar

Ângulo limpo, produto inteiro, sem overlays de imprensa. Foto de imprensa com overlays
(header/QR/colagem/placa) pode ser limpa localmente antes de subir (PIL: crop de margem,
patch de fundo por linha para QR/colagem). · 09/12/2026 · 1 amostra — evidência: folha de
press limpa e aceita na geração.

## Prompts que funcionaram

- **Mão de direção do país-alvo:** Brasil = "left-hand drive, steering wheel on the left side";
  TODOS os interiores do mesmo produto consistentes entre si. · 09/12/2026 · confirmado
  (3 campanhas: Nov2026, Dez2026, Lancamento-X1-Dez2026).
- **Portas fechadas por padrão** ("all doors closed") — dobradiças/lados ambíguos; se
  essencial, especificar qual porta e onde está a dobradiça. · 09/12/2026 · 1 amostra.
- **Placa em branco:** "empty blank white license plate" + carroceria "completely plain
  smooth, no lettering, no badges". · 09/12/2026 · confirmado (3 campanhas: Nov2026,
  Dez2026, Lancamento-X1-Dez2026).
- **Medição de coordenadas para parches/máscaras:** folha de contato com GRADE de pixels
  rotulada (crop ampliado + labels a cada 20 px) em vez de estimar a olho — resolveu placas
  e faixa azul "D" da placa UE na primeira tentativa após 2 erros de estimativa. · 10/12/2026 · 1 amostra.

## Falhas conhecidas e ação

- **Telas do painel/multimídia com glifos** (letras, números, CJK): "no readable text" NÃO
  basta. Ação validada (geral): "screens off / dark blank screens" + gradiente abstrato —
  ver `..\comportamento-h3.md` (Texto, glifos e microdetalhes). Na categoria, aplicar a TODAS
  as telas visíveis do interior (multimídia, cluster, painel). · 09/12/2026 · 1 amostra.
- **Interior de imprensa com glitch/duplicatas no topo (telas + recolagem):** fill escuro
  virou RETÂNGULO literal no output e o paste de banda DUPLICOU adereços (turbinas). Ação
  validada: CROP da faixa superior (excluir telas e duplicatas de uma vez) e subir o recorte
  — output sem telas = zero risco de glifo. · 10/12/2026 · 1 amostra (GLA painel, POST-01 Nov2026).
- **Placa/texto da ref de cenário herdado pelo resultado:** foto de imprensa/rua com placa
  legível → cobrir ANTES de subir. Técnica validada para foto com placa EU (faixa azul):
  expandir a faixa ~5,6× a altura dela e preencher com a cor do anel da placa; conferir
  visual antes de subir. · 09/12/2026 · 1 amostra — evidência: placa coberta em folha de
  press, resultado sem placa herdada.
- **Logo na parede da ref de loja (fotos de estoque):** cobrir com parede vizinha E
  DESSATURAR o remendo — a lataria branca/brilhante reflete o entorno e um remendo
  colorido tinge os reflexos do carro. · 09/12/2026 · 1 amostra — evidência: ghost
  rosado do remendo no POST-05, eliminado com dessaturação antes de gerar.
- **Lettering do lojista (placa dos anúncios, badge no carro, adesivo no vidro):**
  cobrir/parchear ANTES de subir (flat fill com a cor do anel) — a placa com texto do
  lojista é herdada como lettering no resultado. · 09/12/2026 · 1 amostra
  (Q3 do estoque B3, POST-05 Dez2026 — 5 placas + 2 badges + 1 vidro parcheados, 0 herdados).

## Checklist de QC específico

- Confronte emblemas/wordmarks com a foto real: tipo, tamanho, posição — e vigie a troca de
  marca (duas marcas na mesma imagem = risco).
- Acabamento (fosco/brilhante), cor das partes (retrovisores, rodas, grade), deformação.
- Placa: em branco em TODOS os cards; nenhuma placa herdada da ref de cenário.

## Adereços de cena comuns

- Ambiente de stand/revenda: piso de garagem, sinalização discreta, luz de showroom —
  adereços de cena, nunca parte do produto.
- Vestígio de consumo típico: marcas de uso em piso, sujeira leve de rodagem, chuva/piso
  molhado conforme a ideia criativa.

## Fontes de referência de foto (ferramenta da categoria)

- **wheelsage (foto de imprensa de veículos):** URL direta do original em
  `s3.wheelsage.org/picture/...` dá 403 quando carrega o sufixo `_` + 16 hex (variante
  processada) — REMOVER o sufixo; thumb → original: trocar `/format/picture/picture-thumb-medium/`
  por `/picture/` e `.avif` por `.jpeg`. · 08/12/2026 · confirmado (1 campanha — Dez2026,
  3 produtos: Toro, Creta, Nivus).
- **Listagem de galeria wheelsage:** SSR só em `/category/...` e rotas folha — usar o BROWSER
  do OpenCode (scroll + extrair `a[href*="/pictures/"]` + `img.currentSrc`) quando o urllib
  pegar só o shell SPA. · 09/12/2026 · 1 amostra.
