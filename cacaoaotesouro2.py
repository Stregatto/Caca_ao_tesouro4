import pygame, random, sys

pygame.init()

# Configurações básicas
L, A = 600, 700
tela = pygame.display.set_mode((L, A))
pygame.display.set_caption("Caça ao Tesouro")
font = pygame.font.SysFont(None, 40)

# Cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
CINZA = (180, 180, 180)
AMARELO = (255, 215, 0)
VERMELHO = (200, 0, 0)

# Tabuleiro
LINHAS = COLUNAS = 4
TAM = 120
MARGEM = 10
tab = [["" for _ in range(COLUNAS)] for _ in range(LINHAS)]
revelado = [[False]*COLUNAS for _ in range(LINHAS)]

# Função para vizinhos
def vizinhos(l, c):
    v = []
    if l > 0: v.append((l-1, c))
    if l < LINHAS-1: v.append((l+1, c))
    if c > 0: v.append((l, c-1))
    if c < COLUNAS-1: v.append((l, c+1))
    return v

# Distribuir tesouros e buracos
pos = [(l, c) for l in range(LINHAS) for c in range(COLUNAS)]
random.shuffle(pos)
for l, c in pos[:6]: tab[l][c] = "T"
for l, c in pos[6:9]: tab[l][c] = "B"
for l in range(LINHAS):
    for c in range(COLUNAS):
        if tab[l][c] == "":
            tab[l][c] = str(sum(tab[x][y] == "T" for x, y in vizinhos(l, c)))

# Pontos e controle
pontos = [0, 0]
jogador = 0
fim = False

# Função de clique
def clicar(mx, my):
    global jogador, fim
    for l in range(LINHAS):
        for c in range(COLUNAS):
            x, y = 50 + c*(TAM+MARGEM), 100 + l*(TAM+MARGEM)
            rect = pygame.Rect(x, y, TAM, TAM)
            if rect.collidepoint(mx, my) and not revelado[l][c]:
                revelado[l][c] = True
                v = tab[l][c]
                if v == "T": pontos[jogador] += 100
                elif v == "B": pontos[jogador] = max(0, pontos[jogador]-50)
                jogador = 1 - jogador
    fim = all(all(r for r in linha) for linha in revelado)

# Função para desenhar
def desenhar():
    tela.fill(BRANCO)
    # mostrar pontos
    p1 = font.render(f"J1: {pontos[0]}", True, PRETO)
    p2 = font.render(f"J2: {pontos[1]}", True, PRETO)
    tela.blit(p1, (50, 30))
    tela.blit(p2, (L-150, 30))
    # desenhar tabuleiro
    for l in range(LINHAS):
        for c in range(COLUNAS):
            x, y = 50 + c*(TAM+MARGEM), 100 + l*(TAM+MARGEM)
            rect = pygame.Rect(x, y, TAM, TAM)
            pygame.draw.rect(tela, PRETO, rect, 2)
            if revelado[l][c]:
                if tab[l][c] == "T":
                    pygame.draw.rect(tela, AMARELO, rect)
                    txt = font.render("T", True, PRETO)
                elif tab[l][c] == "B":
                    pygame.draw.rect(tela, VERMELHO, rect)
                    txt = font.render("B", True, BRANCO)
                else:
                    pygame.draw.rect(tela, CINZA, rect)
                    txt = font.render(tab[l][c], True, PRETO)
                tela.blit(txt, (x+TAM/2-10, y+TAM/2-20))
            else:
                pygame.draw.rect(tela, CINZA, rect)
    # mensagem final
    if fim:
        if pontos[0] > pontos[1]: msg = "Jogador 1 venceu!"
        elif pontos[1] > pontos[0]: msg = "Jogador 2 venceu!"
        else: msg = "Empate!"
        t = font.render(msg, True, (0,150,0))
        tela.blit(t, (L/2 - 150, A - 60))
    pygame.display.flip()

# Loop principal
clock = pygame.time.Clock()
while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        if e.type == pygame.MOUSEBUTTONDOWN:
            clicar(*e.pos)
    desenhar()
    clock.tick(30)
