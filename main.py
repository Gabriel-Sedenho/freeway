#importando o pygame
import pygame
from classe_inimigo import Inimigo
from classe_jogador import Jogador
from classe_jogador2 import Jogador2
from caminho_relativo import resource_path as rp

#dicionario de cores
cores = {"vermelho" : (255,0,0),
         "azul" : (0,0,255),
         "cinza": (100,100,100),
         "verde": (6,250,47),
         "preto": (0,0,0)}

pygame.init() #inicializa os modulos do pygame, a maioria funciona sem, mas alguns nescessitam

#criando a tela
tela = pygame.display.set_mode((1600,900))

#criando um clock
clock = pygame.time.Clock()

#alterando o titulo da janela
pygame.display.set_caption("Freeway")

#mudando a cor da janela
tela.fill(cores["verde"])
#carregando imagens
fundo = pygame.image.load(rp("src/img/road.png"))
menu = pygame.image.load(rp("src/img/menu.png"))
game_over = pygame.image.load(rp("src/img/game_over.png"))
vitoria = pygame.image.load(rp("src/img/vitoria.png"))

#carregar a fonte de texto
fonte = pygame.font.SysFont("Arial", 18)

#diminuindo o tamanho da imagem
fundo = pygame.transform.scale(fundo, (1600,900))
menu = pygame.transform.scale(menu, (1600,900))
game_over = pygame.transform.scale(game_over, (1600,900))
vitoria = pygame.transform.scale(vitoria, (1600,900))




#instanciando uma classe
lista_inimigos = [ Inimigo(rp("src/img/carro.png")), Inimigo(rp("src/img/batmovel.png")), Inimigo(rp("src/img/carro.png")), Inimigo(rp("src/img/batmovel.png")),Inimigo(rp("src/img/carro.png")), Inimigo(rp("src/img/batmovel.png")), Inimigo(rp("src/img/carro.png")), Inimigo(rp("src/img/batmovel.png")), Inimigo(rp("src/img/carro.png")), Inimigo(rp("src/img/batmovel.png"))]

#instaciando o jogador
miranha = Jogador()
miles = Jogador2()


#criando uma variavel que vai definir a posição da imagem




status_jogo = "inicio"


#criar um loop infinito para manter a janela aberta
rodando = True
while rodando:
    lista_eventos = pygame.event.get() #pego todos os eventos que acontecem na janela
    for evento in lista_eventos: #percorro os eventos
        if evento.type == pygame.QUIT: #verifico se um deles é pra sair 
            rodando = False

    #pintando a tela para apagar tudo
    tela.fill(cores["verde"])

    #pegando a lista de teclas pressionadas
    teclas_pressionadas = pygame.key.get_pressed()

    if status_jogo == "inicio":
        tela.blit(menu, (0,0))
        if teclas_pressionadas[pygame.K_KP_ENTER] or teclas_pressionadas[pygame.K_RETURN]:
            status_jogo = "jogando"
            contador_vidas = 3
            pontuacao = 0
    if status_jogo == "derrota":
        tela.blit(game_over,(0,0))
        if teclas_pressionadas[pygame.K_KP_ENTER] or teclas_pressionadas[pygame.K_RETURN]:
            status_jogo = "inicio"
            contador_vidas = 3
            


    if status_jogo == "jogando":
        #exibindo as imagens
        tela.blit(fundo, (0,0))

        #inserindo o texto
        texto_vida = fonte.render(f"Vidas: {contador_vidas}", False, cores["vermelho"], None)
        texto_pontuação = fonte.render(f"pontuação: {pontuacao}", True, cores["preto"], None)
        tela.blit(texto_pontuação, (0,0))
        tela.blit(texto_vida, (1500,0))
        
        
        miranha.exibir(tela)
        miranha.andar(teclas_pressionadas)
        miles.exibir(tela)
        miles.andar(teclas_pressionadas)
        

        # tela.blit(miles, (pos_x_miles,pos_y_miles))

        #fazendo o inimigo andar
        for inimigo in lista_inimigos:
            inimigo.andar()
            inimigo.exibir(tela)

            #colocando colisão
            if miles.mascara.overlap(inimigo.mascara,(inimigo.pos_inimigo-miles.pos_x, inimigo.posição_y_inimigo-miles.pos_y)):
                inimigo.emitir_som()
                inimigo.voltar()
                miles.voltar()
                contador_vidas -= 1
                if contador_vidas == 0:
                    status_jogo = "derrota"
            
            #vitoria
            if miles.pos_y == 0:
                tela.blit(vitoria, (0,0))
                inimigo.voltar()
                if teclas_pressionadas[pygame.K_KP_ENTER] or teclas_pressionadas[pygame.K_RETURN]:
                    pontuacao += 100
                    miles.voltar()
                    status_jogo = "jogando"


            if miranha.mascara.overlap(inimigo.mascara,(inimigo.pos_inimigo-miranha.pos_x, inimigo.posição_y_inimigo-miranha.pos_y)):
                inimigo.emitir_som()
                inimigo.voltar()
                miranha.voltar()
                contador_vidas -= 1
                if contador_vidas == 0:
                    status_jogo = "derrota"
            
            #vitoria
            if miranha.pos_y == 0:
                tela.blit(vitoria, (0,0))
                inimigo.voltar()
                if teclas_pressionadas[pygame.K_KP_ENTER] or teclas_pressionadas[pygame.K_RETURN]:
                    pontuacao += 100
                    status_jogo = "jogando"
                    miranha.voltar()
                
    #atualizando a tela
    pygame.display.update()

    #controlando o fps
    clock.tick(60)