# Protocolo de manutenção do conhecimento

Ler SÓ ao fechar uma sessão de trabalho. Aplica-se a TODOS os arquivos vivos da pasta
`conhecimento\` (ao lado da pasta das skills): `CONHECIMENTO-COMFYUI.md`, `comportamento-h3.md`,
`defaults-de-ia.md`, `categorias\<categoria>.md` e `_indice.md`.

## 1. Teste do alcance (para onde vai cada lição)

Destino pela NATUREZA da lição, nunca pelo lugar onde foi descoberta:
1. **Fato sobre a instalação/ferramentas** (caminhos, workflows, slots, formato de saída,
   comportamento de upload/validate/submit/job) → `CONHECIMENTO-COMFYUI.md`.
2. **Comportamento do modelo H3 válido para qualquer produto** (sintoma → ação) →
   `comportamento-h3.md`, em termos gerais (exemplos de categoria entre parênteses, nunca
   como regra).
3. **Depende do TIPO de produto** (roteiro de ângulos, ficha, prompts, falhas e QC
   específicos) → `categorias\<categoria>.md`. Sem categoria clara: a mais próxima (avisar o
   usuário e registrar em `_indice.md`).
4. **Estética a evitar (defaults de IA)** → `defaults-de-ia.md`.
5. **Proposta de mudança de MÉTODO** (algo que exigiria editar uma skill) → `PROPOSTAS-SKILL.md`
   com problema · evidência · mudança sugerida · impacto. O agente NUNCA edita skill — propõe,
   e o usuário decide.

## 2. Formato obrigatório de cada entrada

**Data · confiança ("1 amostra" ou "confirmado em N campanhas") · evidência (1 linha).**
Sem esses três campos, a entrada não entra.

## 3. Regra de confiança

- **1 amostra ≠ regra:** entrada nova com uma única observação é "1 amostra" (observação)
  até confirmar em outra campanha; ao confirmar, promover para "confirmado em N campanhas"
  e reescrever a linha sem hedging desnecessário.
- Divergência de resultado entre campanhas: manter a condição que distingue (o que muda de
  um caso para o outro) na própria linha, em meia frase.

## 4. Estado atual, não história

- **Reescreva a linha existente em vez de empilhar** — nunca "tentativa 1… tentativa 2…".
- **Instrução refutada:** apague-a ou marque `❌ REFUTADO` com o porquê em meia linha; NUNCA
  empilhe tentativas.
- **Refutações antigas (>60 dias) já consolidadas:** APAGUE — a refutação cumpriu seu papel
  quando a recomendação nova está consolidada.
- **Duplicado de skill:** apague daqui — a skill é a fonte do método. **Contradiz skill?**
  NÃO edite a skill: registre em `PROPOSTAS-SKILL.md` e apague a divergência daqui (uma só
  fonte de verdade por tema).
- **"Pendências" que não são pendências** (fatos já validados): apague ou vire linha de fato.

## 5. Orçamentos de referência (por arquivo)

| Arquivo | Orçamento |
|---|---|
| `CONHECIMENTO-COMFYUI.md` | ~1.200 tokens |
| `comportamento-h3.md` | ~1.500 |
| cada `categorias\<categoria>.md` | ~1.200 |
| `defaults-de-ia.md` | ~600 |

Flexíveis: medir com o comando abaixo ao fechar a sessão. Acima de **~25% do orçamento**,
aplicar poda NESTA ordEM: (a) fundir entradas que dizem a mesma coisa; (b) apagar refutações
antigas (regra 4); (c) dividir categoria que cresceu em arquivo próprio (nova entrada no
`_indice.md`). Contagem:
`python -c "import io; t=io.open(r'<caminho-do-arquivo>', encoding='utf-8').read(); print(len(t)//4, 'tokens ~', len(t), 'chars')"`

## 6. Varredura de resíduo (a cada manutenção)

- **Datas de sessão e nomes de campanha** só nos arquivos vivos (`conhecimento\` e
  `RESUMO-SESSAO-*.md`) — NUNCA em skills/agent (congelados; se aparecer, é proposta).
- **Nenhum caminho de máquina em skills/agent** — caminhos moram só no
  `CONHECIMENTO-COMFYUI.md`.
- **Nenhuma referência a "linha N"** de arquivo vivo em skills/agent — referenciar por tema.
- Nas skills/agents, menção a coisa ausente = ruído (sai); guarda contra tentação real =
  sinal (fica, sem a história). Datas de manutenção/origem pertencem só aos arquivos vivos.

## 7. Skills são intocáveis

O agente NUNCA edita arquivos de skill nem pastas de skill (nada dentro de `skills\`).
Toda mudança de método percebida em uso vira proposta em `PROPOSTAS-SKILL.md`. Exceção única:
o USUÁRIO aplicando propostas aprovadas, fora da sessão de uso.

## 8. Regra de promoção entre categorias

Quando a TERCEIRA categoria registrar o mesmo problema já presente em duas outras, o agente
PROPÕE (em `PROPOSTAS-SKILL.md`… ou, se for extração de conhecimento, como anotação aqui
aguardando o usuário) criar um arquivo de "traços" compartilhado (ex.: `categorias\_tracos.md`)
— NUNCA cria sozinho.

## 9. Nunca copie aqui payload/JSON/registro de prompt_id

Isso é coisa de RESUMO de sessão.
