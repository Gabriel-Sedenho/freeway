import pygame
from caminho_relativo import resource_path as rp

class Jogador2:
    def __init__(self):
        self.imagem = pygame.image.load(rp("src/img/miles.png"))
        self.imagem = pygame.transform.scale_by(self.imagem,0.3)
        self.pos_x = 400
        self.pos_y = 750
        


        self.mascara = pygame.mask.from_surface(self.imagem)
    def andar(self, teclas_pressionadas):
        
#verifico de a tecla d está pressionada
        if teclas_pressionadas[pygame.K_d]:
            if self.pos_x < 1600 - self.imagem.get_width():
                self.pos_x += 10
        #verifico se a tecla a está pressionada
        if teclas_pressionadas[pygame.K_a]:
            if self.pos_x > 0:
                self.pos_x -= 10
        #verifico se a tecla w está pressionada
        if teclas_pressionadas[pygame.K_w]:
            if self.pos_y > 0:
                self.pos_y -= 10
        #verifico se a tecla s está pressionada
        if teclas_pressionadas[pygame.K_s]:
            if self.pos_y < 900 - self.imagem.get_height():
                self.pos_y += 10

    def exibir(self,tela_do_jogo):
        tela_do_jogo.blit(self.imagem, (self.pos_x, self.pos_y))

    def voltar(self):
        self.pos_x = 400
        self.pos_y = 750