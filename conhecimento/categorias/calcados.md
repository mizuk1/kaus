# Categoria: calçados (chuteiras, sneakers, qualquer calçado como produto)

Ler ANTES do plano quando o produto for calçado. Os cuidados valem também para geração e QC.
Fatos de ferramenta → `..\CONHECIMENTO-COMFYUI.md`; comportamento geral do modelo →
`..\comportamento-h3.md`.

## Quando se aplica

Qualquer calçado como produto principal (chuteira, sneaker, tênis casual). NÃO usar para
calçado em cena distante/complementar.

## Ficha do produto (campos obrigatórios, além dos padrões)

- **ACABAMENTO por material**, separadamente: corpo (couro/sintético — fosco/acetinado),
  detalhes metálicos/cromados (espelhado — reflete a CENA, nunca pintura chapada), sola
  (translúcida/opaca, cor) e texto em relevo da marca.
- **Elementos pequenos pendurados/móveis** (correntes, pingentes, cadarços, tags): listar
  explicitamente — são o item mais provável de "derreter" ou virar gibberish no QC. ·
  09/12/2026 · 1 amostra.
- **Ângulos disponíveis na ref:** calçado quase sempre tem ref de UM ângulo (lateral). Todo
  outro ângulo (3/4, traseira, em uso no pé) é COMANDADO por prompt + a mesma ref — nunca
  improvisado; registrar no plano qual ângulo vem de ref e qual vem de comando. ·
  09/12/2026 · 1 amostra.
- **Partes que a ref não mostra:** declarar na ficha E descrever no prompt mesmo fora do
  quadro (regra geral: "partes ausentes" no `..\comportamento-h3.md`). · 09/12/2026 · 1 amostra.

## Roteiro de ângulos

Lateral (ref típica) · 3/4 · macro frontal · sola · em uso no pé. O que não existir em ref é
comando + a mesma ref.

## Prompts que funcionaram

- Face visível declarada + negação da oposta ("its white quilted upper facing the camera;
  never the sole facing the camera") — ver comportamento-h3 (ângulo comandado). ·
  09/12/2026 · 1 amostra — resolveu em 1 retry.
- Sola descrita mesmo fora do quadro ("translucent gradient studded sole, never a flat white
  rubber sole") · 09/12/2026 · 1 amostra.

## Falhas conhecidas e ação

- **Sola inventada quando a ref não a mostra** (completada com a versão mais popular do
  modelo): ficha declara a sola + prompt a descreve; QC confere a borda inferior. Generalização
  no `..\comportamento-h3.md`. · 09/12/2026 · 1 amostra.
- **Ângulo comandado vira a face oposta** (comando de deitar virou vista da sola): ação geral
  no `..\comportamento-h3.md`. · 09/12/2026 · 1 amostra.
- **Microtexto garbled em emblema pequeno da lingueta** (pino numerado): tratável como
  ressalva padrão de microtexto (invisível em 1080×1350). Ver `..\comportamento-h3.md`. ·
  09/12/2026 · 1 amostra.
- **Corrente reproduz BEM** (elos e pedras fiéis) mas pode dobrar o trajeto (passagem dupla):
  QC contra a ref; se a corrente for styling (não componente), aceitar presença/ausência por
  card conforme a ref usada. · 09/12/2026 · 1 amostra.

## Checklist de QC específico

- Logo lateral: posição, proporção e acabamento (cromado espelhado) contra a foto real — o
  cromado deve conter REFLEXOS da cena, não um gradiente chapado.
- Corrente/pingente: contagem de elos, forma do pingente, sem letras inventadas.
- Sola: travas/cravos com contagem e forma plausíveis, cor translúcida coerente.
- Costura: linhas contínuas (não flutuando nem atravessando painéis).
- Em uso (pé): proporção pé/corpo, calcanhar assentado, sombra de contato com o chão.
- Continuidade entre cards: MESMA sola, MESMO acabamento do corpo, MESMA corrente em todos.

## Adereços de cena comuns

- Vestígio de consumo típico: marca de grama/barro no couro, desgaste na sola, bola/piso —
  NÃO o default de mesa (xícara, folhas).
- Corrente/elemento pendurado costuma ser styling de campanha (adereço declarado no plano),
  nunca parte da ficha do produto.
