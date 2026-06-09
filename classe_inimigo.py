import pygame
import random
from caminho_relativo import resource_path as rp

class Inimigo:

    def __init__(self, endereco_imagem):
        self.imagem = pygame.image.load(endereco_imagem)
        self.imagem = pygame.transform.scale_by(self.imagem, 0.3)

    
        #criando um atributo que vai definir a posição do inimigo
        self.pos_inimigo = 0 - self.imagem.get_width()

        #criando um atributo 
        self.posição_y_inimigo = random.randint(100,600)
        self.velocidade = random.randint(1,20)

        self.som = pygame.mixer.Sound(rp("src/sound/Voicy_HEHEHEHA.mp3"))
        
        #criando uma mascara para ser usado na verificação da colisão
        self.mascara = pygame.mask.from_surface(self.imagem)
    def andar(self):
        if self.pos_inimigo < 1600:
            self.pos_inimigo += self.velocidade
            if self.pos_inimigo >= 1600:
                self.pos_inimigo = 0 -self.imagem.get_width()
    def voltar(self):
            self.pos_inimigo = -100
            self.posição_y_inimigo = random.randint (100,600)

        #criando um atributo 
            self.posição_y_inimigo = random.randint(200,550)
            self.velocidade = random.randint(1,20)


    def exibir(self,tela_do_jogo):
        tela_do_jogo.blit(self.imagem, (self.pos_inimigo,self.posição_y_inimigo))

    def emitir_som(self):
         self.som.play()