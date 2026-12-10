---
name: design-direcao-arte
description: Planejar a direção de arte de um kit de social media para qualquer marca — perfil do consumidor, ideia criativa, moodboard de cenário com ficha de DNA, referências do produto real, roteiro de fotos, mapa card×ativo e prompt por imagem. Use ao iniciar uma campanha, antes de gerar imagens, ou quando o usuário pedir planejamento de posts/direção de arte.
---

# Direção de arte — do briefing ao plano visual

Transformar briefing + marca em **`PLANO-VISUAL.md`** + referências do produto real
(`_mockups-<marca>\assets\refs\`) quando o produto existir no mercado. Gerar sem este plano
produz kit "de post" e sem produto.

**Categoria do produto:** leia `conhecimento\categorias\_indice.md` (pasta `conhecimento\`,
ao lado da pasta das skills), escolha ou crie a categoria mais próxima, informe qual escolheu
e por quê, e leia o arquivo da categoria ANTES do plano — cuidados e vocabulário específicos
ficam lá, nunca no corpo da skill.

## Etapa 1 — Perfil do consumidor

Responda antes de qualquer prompt:
1. Quem é o consumidor final? (perfil, faixa de preço, momento de vida)
2. Como é a vida atual/aspiracional dele?
3. Que cenário — visto no fundo de um post — faz ele pensar "isso é para mim"?

## Etapa 2 — IDEIA CRIATIVA (antes de qualquer cenário)

Em 1–2 frases: o que o post quer que o consumidor **sinta/imagine** e por que **ESSE**
contexto — não um contexto genérico do segmento. O cenário é derivado da ideia, nunca o
contrário.

**Defaults de IA (obrigatório):** leitura OBRIGATÓRIA de `conhecimento\defaults-de-ia.md` ao
iniciar a ideia criativa e novamente no QC; o plano lista os defaults evitados e justifica
qualquer um que for mantido (a ideia criativa é a única justificativa aceita).

**Vestígio de contexto de consumo (obrigatório + teste dos 3 segundos):** a ideia criativa
TEM que aparecer na imagem em pelo menos um vestígio concreto — objeto, material,
**estrutura característica do lugar**, marca de uso: vestígio específico do consumidor e da
ideia criativa, nunca um default listado em `defaults-de-ia.md`, sem marcas de terceiros —
**listado no plano** (tabela
card × vestígio). Teste dos 3 segundos: **sem ler o plano, alguém do público-alvo
reconheceria o contexto da ideia criativa nesta imagem?** Marca sutil não vale: o
vestígio tem que ser identificável à primeira vista. Registre no plano QUAL elemento
carrega a ideia e EM QUE CARDS aparece. Cenário bonito sem vestígio = ideia que não
entrou na imagem.

## Etapa 3 — MOODBOARD de cenário/atmosfera (imagem, não texto)

**Ordem obrigatória (inequívoca):**
1. **O agente busca e baixa SOZINHO primeiro** — 3–6 imagens de cenário/atmosfera
   (web/Pexels/Pinterest), consultas DISTINTAS derivadas da ideia criativa e do consumidor,
   NUNCA do produto. Não pedir nada ao usuário antes desta tentativa.
2. **Registre no PLANO-VISUAL o que tentou e o que falhou** (cada consulta; bloqueios/401/404).
3. **Só então peça ao usuário o que faltar** — UMA vez: "salve N imagens de referência em
   `assets\refs\cenario\` e me avise" — e siga o resto do plano enquanto espera. NUNCA
   invente URLs.
4. **Moodboard fornecido pelo usuário** (`assets\refs\cenario\` já povoado): tem prioridade
   sobre buscas; o agente só pesquisa para completar o que faltar.

Critérios de aceitação de cada imagem: sem texto, sem marcas alheias, sem rostos
identificáveis, sem produto concorrente em destaque, resolução usável. Ref de cenário com
texto/placa identificável é aceita SE o texto for coberto/reparado localmente ANTES do
upload — registre o reparo no PLANO-VISUAL e confira no resultado que nenhum resíduo de
texto foi herdado (técnica de cobertura por categoria: `conhecimento\categorias\`). Salve em
`_mockups-<marca>\assets\refs\cenario\` com nomes descritivos e registre a URL de origem
de cada uma no PLANO-VISUAL.

## Etapa 4 — FICHA DE DNA por referência (1 linha cada)

luz (direção/dureza/cor) · paleta · composição e altura da câmera · lente/profundidade de
campo · materiais e texturas · atmosfera · imperfeições naturais. O DNA alimenta os prompts;
a ref **não é copiada**.

**Regra de originalidade:** o resultado final não pode ficar visualmente quase idêntico a uma
ref. Se ficar: regenerar com outra ref ou mudar ângulo/enquadramento.

## Etapa 5 — Referências do PRODUTO REAL (obrigatório quando o produto existe no mercado)

O produto não pode ser inventado pela IA (regra 9 da mestre):

1. **Busque fotos reais do produto EXATO** (variante/versão certa do briefing) — consultas
   `<produto> <variante> <ângulo/detalhe>`; imprensa/press kits/lojas/classificados entregam
   ângulos limpos.
2. **Baixe 4–10 fotos** cobrindo o roteiro (etapa 6): alta resolução, produto inteiro, fundo
   limpo, sem texto sobreposto.
3. Salve em `_mockups-<marca>\assets\refs\<produto>\` com nomes descritivos (`ref-principal.png`,
   `ref-uso.png`, `ref-detalhe.png`…). Insumo da geração, não é entrega.
4. Ângulo não encontrado → NÃO improvise com t2i: refs mais próximas + prompt comandando o
   ângulo/cena. Documente no plano a tabela referência → ângulo.
5. **Logo da marca** (só se deva aparecer NA CENA — embalagem, fachada, uniforme): baixe a
   logo OFICIAL (site da marca, press kit) para `refs\<marca>\logo\`. NUNCA gere logo de
   cabeça; sem logo oficial, a logo não entra na geração (vai para o Photoshop).
6. **Ficha do produto no PLANO-VISUAL (antes de gerar)**: acabamento por material,
   cor das partes, proporção **e "elementos que NÃO fazem parte do produto (adereços da
   cena)"** — objetos de styling da campanha, embalagem: item de styling criativo
   constaria aí, NUNCA na ficha do produto; o prompt o trata como adereço opcional
   declarado, e o QC de continuidade não o exige em todos os cards.

## Etapa 6 — Roteiro de fotos do produto (o coração do kit)

Card a card, qual imagem do produto aparece. Menu genérico: herói em cena · em uso · macro de
detalhe · kit/embalagem · antes/depois · momento do dia a dia do consumidor. O que "MARCA" no
produto é o detalhe exclusivo (o traço que o identifica). **Parâmetro: ≥ metade dos cards com
imagem do produto.** Produto real? Cada foto indica de qual(is) referência(is) deriva.

## Etapa 7 — Mapa card × fundo (1 imagem por card)

Para cada card: a **única imagem de fundo** (`card-NN.png`, resolução nativa, sem texto/
elementos) e a **zona de texto livre** onde entra a tipografia no Photoshop.

| Tipo | Uso | Padrão |
|---|---|---|
| `capa` | Card 1 | Cena hero com área limpa para o título grande |
| `conteudo` | Cards de texto | Mesma família de cena com ampla área limpa |
| `ficha` | Specs | Cenário com lateral limpa (chips = Photoshop) |
| `produto` | Cards de foto | Foto do produto full-bleed (a imagem É o fundo) |
| `cta` | Card final | Cenário escuro/high-contrast com área central limpa |

**Coerência visual:** todos os fundos do post na mesma família de DNA (luz/paleta/materiais) —
repita os descritores do DNA entre os prompts. Varie o ângulo do produto entre cards.

## Etapa 8 — Selo promocional (somente campanha com promoção)

**Um selo por promoção** (material de entrega): forma escultural + relevo 3D sutil + cor da
marca dominante; **SEM TEXTO** (a tipografia da promoção é do Photoshop; centro com área p/
texto). Entrega: PNG sem fundo — pipeline de recorte em `design-geracao-lote`. Nome:
`SELOS\selo-<promo>.png`.

## Etapa 9 — Prompt por imagem

Em inglês (formato: `minimaxh3-image-t2i-prompting`; com referência:
`minimaxh3-image-edit-prompting` — siga essas skills para a estrutura; não duplique o
conteúdo delas aqui). Regras de conteúdo:
- **Nunca texto/lettering**: feche com "no text, no lettering, no watermark, no logos".
- **Nunca nomeie espaços de texto** ("headline", "label", "title", "bottom bar") — o H3
  preenche o slot com gibberish mesmo com "no text". Área de tipografia descrita só
  geometricamente.
- Telas/displays: "... free of letters, numbers and characters of any alphabet".
- Cor da marca em hex quando o elemento for da marca.
- **Produto real**: NUNCA descreva o produto e espere que a IA acerte (inventa genérico "sem a
  marca") — a mecânica de referência está em `design-geracao-lote` (Produto real). No prompt:
  a referência define o PRODUTO; o prompt define CENA, ÂNGULO e LUZ.
- **Logo na cena**: só com a logo oficial na folha de referências (última célula, "the exact
  logo shown in <Picture N>"); QC letra/proporção/cores — persistindo distorção, entregue sem
  logo (Photoshop).
- **Selo**: sticker flat, "centered on a pure solid white background with generous empty
  margin" (o branco puro é o canal do recorte).

**Contra a "cara de IA" (obrigatório em TODO prompt, derivado do DNA da etapa 4):**
- câmera: altura/ponto de vista e lente (normal, grande-angular, tele) coerentes com a ref;
- luz do TIPO observado na ref (direção/dureza/cor) — NUNCA o rótulo genérico ("golden hour");
- um detalhe de contexto de consumo (objeto, material, vestígio de uso) compatível com o
  público — vestígio específico do consumidor e da ideia criativa, nunca um default listado
  em `defaults-de-ia.md`, sem marcas de terceiros;
- textura/grão fotográfico sutil;
- ≥1 imperfeição natural plausível (cena viva, não render de catálogo).

## Entregável — PLANO-VISUAL.md

1. Perfil do consumidor (as 3 respostas da etapa 1)
2. **Ideia criativa + defaults de IA evitados** (e justificativa dos mantidos)
3. **Moodboard: tabela ref → URL de origem → Ficha de DNA (1 linha)**
   - **Prioridade do moodboard do usuário:** se o cliente forneceu imagens de cenário em
     `assets\refs\cenario\`, elas têm prioridade sobre qualquer busca (Pexels/Unsplash);
     o agente só pesquisa para completar o que faltar (ângulo/atmosfera ausente) — nunca
     para substituir o que já foi dado.
4. Referências do produto real: tabela arquivo → ângulo/função (se aplicável)
5. Mapa card × fundo (card | `card-NN.png` | fundo | zona de texto livre)
6. Conceito do selo (se promoção): forma, cor, ornamento — sem texto
7. Lista de geração: arquivo | tamanho | seed | modo (ref/t2i) + referências | prompt completo
8. Textos/legenda por card (quando o briefing os traz)

Daí siga para `design-geracao-lote`.

## Checklist pré-geração (itens de plano + QC de conjunto)

Verificados no plano (fase 1) e de novo na QC de conjunto (fase 2):

a) **Continuidade do produto entre cards** — comparar as partes que definem o produto
   NESTA categoria (consulte o arquivo da categoria em `conhecimento\categorias\`) entre
   TODOS os cards do post. Divergência = defeito MODERADO mesmo com cada card isolado ok. Corrigir o card
   divergente, não todos.
b) **Geometria e física da cena** — oclusão, escala, sombras e reflexos plausíveis: nada
   visível através de superfície opaca, sombras coerentes com a luz declarada, reflexos
   pertencentes ao piso/material.
c) **Elementos reconhecíveis da ref de cenário** que reaparecem em vários cards (objeto,
   letreiro, coluna, fita de luz): LISTAR no plano e justificar como continuidade intencional —
   ou trocar/refazer o crop para não virar assinatura copiada.
d) **Defaults de IA** — re-ler `conhecimento\defaults-de-ia.md` no QC; qualquer default mantido
   tem justificativa da ideia criativa registrada no plano.
e) **Contexto de consumo na imagem** — a ideia criativa aparece em pelo menos UM vestígio
   concreto por post (objeto, material, marca de uso), listado no plano e apontado no card
   em que entra.
f) **Trava anti-díptico no método B** — toda folha dupla cenário|produto fecha o prompt com
   "one single continuous photograph, no panels, no split screen, no side-by-side, no white
   dividing line" (e o prompt abre definindo a foto-alvo).
g) **Portão de aprovação** — campanha com moodboard montado PELO AGENTE: apresentar ideia
   criativa + moodboard + ficha do produto em até 15 linhas e AGUARDAR aprovação antes de
   gerar. Moodboard fornecido pelo usuário (`assets\refs\cenario\`): seguir direto.

## Anti-padrões (julgue o plano antes de entregar)

- Cenário escolhido ANTES da ideia criativa (etapa 2 pulada)
- Color grade de IA como acabamento (teal & orange, ciano saturado, fundo preto + facho
  quente dourado, glitter/partículas em superfícies naturais, golden hour genérico) sem
  justificativa da ideia criativa (checklist d)
- Default de IA mantido sem justificativa no plano — leitura de `conhecimento\defaults-de-ia.md`
  obrigatória na ideia criativa e no QC
- "Pesquisa de referências" em texto (padrões escritos sem imagem) ou consulta derivada do
  produto em vez do consumidor
- Resultado quase idêntico a uma ref (viola a regra de originalidade)
- Cuidados da categoria ignorados (arquivo da categoria em `conhecimento\categorias\` não lido)
- Produto real gerado sem referência (t2i puro) — sai genérico irreconhecível
- Fundo abstrato/gráfico onde deveria haver cenário com vida
- Post de produto sem foto em uso ou sem detalhe exclusivo
- Luz/paleta inconsistentes entre os cards do mesmo post
- Texto gerado na imagem (inclusive gibberish por "espaço de texto" nomeado)
- Fundo genérico que qualquer concorrente usaria sem mudar nada
- Planejar ícones/molduras/elementos como entregáveis (proibido — regra 5)
- Planejar mockup/preview/HTML como etapa do fluxo (proibido — regra 3)
- Selo com texto embutido ou sobre fundo opaco (deve ser PNG transparente, sem texto)

## Fechamento da sessão

Toda lição validada vai para a pasta `conhecimento\` (ao lado da pasta das skills) pelo
teste do alcance — destino, formato e orçamentos em `conhecimento\PROTOCOLO-MANUTENCAO.md`
(ler SÓ ao fechar a sessão). Skills são intocáveis; mudança de método vira proposta em
`conhecimento\PROPOSTAS-SKILL.md`.
