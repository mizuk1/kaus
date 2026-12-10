# recortar-selo.py — torna o fundo do selo transparente (flood fill dos cantos)
# uso: python recortar-selo.py selo.png selo-transparente.png
# Preserva brancos INTERNOS do selo (só inunda a partir das bordas).
from PIL import Image
from collections import deque
import sys

src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGBA")
w, h = im.size
px = im.load()
seen = [[False] * w for _ in range(h)]
q = deque()

def is_bg(p):
    return p[:3] >= (245, 245, 245)

for x in range(w):
    for y in (0, h - 1):
        if is_bg(px[x, y]) and not seen[y][x]:
            seen[y][x] = True
            q.append((x, y))
for y in range(h):
    for x in (0, w - 1):
        if is_bg(px[x, y]) and not seen[y][x]:
            seen[y][x] = True
            q.append((x, y))

while q:
    x, y = q.popleft()
    px[x, y] = (255, 255, 255, 0)
    for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if 0 <= nx < w and 0 <= ny < h and not seen[ny][nx] and is_bg(px[nx, ny]):
            seen[ny][nx] = True
            q.append((nx, ny))

im.save(dst)
print("ok:", dst)
