import pygame
import random

pygame.init()

pygame.display.set_caption("Jogo Snake Python")

largura, altura = 1400, 1000

tela = pygame.display.set_mode((largura, altura))

relogio = pygame.time.Clock()

# cores RGB
preta = (0, 0, 0)
branca = (255, 255, 255)
vermelha = (255, 0, 0)
verde = (0, 255, 0)
amarela = (255, 255, 0)  # Cor para a pontuação

# parâmetros da cobrinha
tamanho_quadrado = 40
velocidade_jogo = 15

# Carregar a imagem do fundo (grass)
grass_img = pygame.image.load('grass.png')  # Substitua pelo caminho correto para o arquivo PNG do fundo
grass_img = pygame.transform.scale(grass_img, (largura, altura))  # Ajusta para cobrir toda a tela sem distorcer

# Carregar a imagem da comida
comida_img = pygame.image.load('apple.png')  # Substitua pelo caminho correto para o arquivo PNG da comida
comida_img = pygame.transform.scale(comida_img, (tamanho_quadrado + 40, tamanho_quadrado + 40))  # Ajusta o tamanho da imagem da comida

def gerar_comida():
    comida_x = round(random.randrange(0, largura - (tamanho_quadrado + 20)) / float(tamanho_quadrado)) * float(tamanho_quadrado)
    comida_y = round(random.randrange(0, altura - (tamanho_quadrado + 20)) / float(tamanho_quadrado)) * float(tamanho_quadrado)
    return comida_x, comida_y

def desenhar_comida(tamanho, comida_x, comida_y):
    # Desenha a comida usando a imagem
    tela.blit(comida_img, (comida_x, comida_y))

def desenhar_cobra(tamanho, pixels):
    for pixel in pixels:
        pygame.draw.rect(tela, branca, [pixel[0], pixel[1], tamanho, tamanho])

def desenhar_pontuacao(pontuacao):
    # Escolher uma fonte estilizada para a pontuação
    fonte = pygame.font.SysFont("Comic Sans MS", 40, True)  # Usando uma fonte mais divertida e em negrito

    # Criar o texto da pontuação
    texto = fonte.render(f"Pontos: {pontuacao}", True, amarela)

    # Adicionar sombra para o texto
    sombra = fonte.render(f"Pontos: {pontuacao}", True, (0, 0, 0))  # Sombra preta
    tela.blit(sombra, [10 + 3, 10 + 3])  # Desenha a sombra deslocada

    # Desenha o texto da pontuação
    tela.blit(texto, [10, 10])  # Desenha o texto da pontuação sobre a sombra

def selecionar_velocidade(tecla):
    if tecla == pygame.K_DOWN:
        velocidade_x = 0
        velocidade_y = tamanho_quadrado
    elif tecla == pygame.K_UP:
        velocidade_x = 0
        velocidade_y = -tamanho_quadrado
    elif tecla == pygame.K_RIGHT:
        velocidade_x = tamanho_quadrado
        velocidade_y = 0
    elif tecla == pygame.K_LEFT:
        velocidade_x = -tamanho_quadrado
        velocidade_y = 0

    return velocidade_x, velocidade_y

def rodar_jogo():
    fim_jogo = False
    x = largura / 2
    y = altura / 2
    velocidade_x = 0
    velocidade_y = 0
    tamanho_cobra = 1
    pixels = []
    comida_x, comida_y = gerar_comida()

    while not fim_jogo:
        # Desenha o fundo antes de qualquer outra coisa
        tela.blit(grass_img, (0, 0))  # Desenha a imagem de fundo na tela, cobrindo toda a área

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                fim_jogo = True
            elif evento.type == pygame.KEYDOWN:
                velocidade_x, velocidade_y = selecionar_velocidade(evento.key)

        # desenhar_comida
        desenhar_comida(tamanho_quadrado, comida_x, comida_y)

        # atualizar a posição da cobra
        if x < 0 or x >= largura or y < 0 or y >= altura:
            fim_jogo = True

        x += velocidade_x
        y += velocidade_y

        # desenhar_cobra
        pixels.append([x, y])
        if len(pixels) > tamanho_cobra:
            del pixels[0]

        # se a cobrinha bateu no próprio corpo
        for pixel in pixels[:-1]:
            if pixel == [x, y]:
                fim_jogo = True

        desenhar_cobra(tamanho_quadrado, pixels)

        # desenhar_pontos
        desenhar_pontuacao(tamanho_cobra - 1)

        # atualização da tela
        pygame.display.update()

        # Verificar se a cobra comeu a comida
        if x >= comida_x and x < comida_x + tamanho_quadrado + 20 and y >= comida_y and y < comida_y + tamanho_quadrado + 20:
            tamanho_cobra += 1
            comida_x, comida_y = gerar_comida()

        relogio.tick(velocidade_jogo)

rodar_jogo()