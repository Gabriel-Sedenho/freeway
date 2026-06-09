import pygame
from caminho_relativo import resource_path as rp
class Jogador:
    def __init__(self):
        self.imagem = pygame.image.load(rp("src/img/miranha.png"))
        self.imagem = pygame.transform.scale_by(self.imagem,0.3)
        
        self.pos_x = 800
        self.pos_y = 750

        self.mascara = pygame.mask.from_surface(self.imagem)
    def andar(self, teclas_pressionadas):
        
        #verifico de a tecla direita está pressionada
        if teclas_pressionadas[pygame.K_RIGHT]:
            if self.pos_x < 1600 - self.imagem.get_width():
                self.pos_x += 10
        #verifico se a tecla esquerda está pressionada
        if teclas_pressionadas[pygame.K_LEFT]:
            if self.pos_x > 0:
                self.pos_x -= 10
        #verifico se a tecla pra cima está pressionada
        if teclas_pressionadas[pygame.K_UP]:
            if self.pos_y > 0:
                self.pos_y -= 10
        #verifico se a tecla pra baixo está pressionada
        if teclas_pressionadas[pygame.K_DOWN]:
            if self.pos_y < 900 - self.imagem.get_height():
                self.pos_y += 10

    def exibir(self,tela_do_jogo):
        tela_do_jogo.blit(self.imagem, (self.pos_x, self.pos_y))

    def voltar(self):
        self.pos_y = 750
        self.pos_x = 800