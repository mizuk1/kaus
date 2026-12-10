---
name: minimaxh3-image-generate
description: Generate images locally with MiniMax H3 Image on this machine — t2i (text-to-image), i2i (edit one reference image), ref (compose multiple reference images) via the comfy-mcp MCP server and ComfyUI. Use when the user wants to actually create, generate, edit, or composite an image on this machine, not just write a prompt.
license: MIT
compatibility: opencode
metadata:
  audience: creator
  workflow: execution
---

## What I do

Executar a geração de imagens NESTA máquina com o MiniMax H3 Image: seleção de modo, tamanho,
seed, saída e troubleshooting.

## Rota

A rota atual é o servidor MCP **`comfy-mcp`** chamado por Code Mode (`execute` — um único
programa JS, payload completo fica no runtime), com **método, receitas e falhas documentados
na skill `design-geracao-lote`** (fonte canônica). Caminhos de máquina e nomes de workflows
ficam no arquivo vivo `design-geracao-lote\CONHECIMENTO-COMFYUI.md` (seção Ambiente). Roteamento:

| Objetivo | Caminho |
|---|---|
| Imagem nova do zero | template `image_minimax_h3_image_t2i` |
| Editar 1 imagem de referência | template `image_minimax_h3_image_edit` — fonte como `<Picture 1>` |
| Compor 2–16 referências | grafos API multi-ref ou folha de referências (ver geracao-lote) |
| Corrigir emblema/elemento | decisão por objetivo: PRESERVAR → inpaint c/ máscara; REMOVER → full-frame |
| ComfyUI não está rodando | linha de lançamento na seção Ambiente do arquivo vivo |

⚠ O atalho `generate_image(prompt)` do comfy-mcp falhou nesta instalação (template padrão pede
checkpoint inexistente) — use os templates H3 acima.

Para o TEXTO do prompt em si → `minimaxh3-image-t2i-prompting` (do zero) /
`minimaxh3-image-edit-prompting` (com referência).
