
import pygame
import random

Game_on = True #para que el juego siga corriendo
Tamaño = 20 #tamaño de pixeles de la serpiente

pygame.init()

screen = pygame.display.set_mode((700, 400))

reloj = pygame.time.Clock()

serpiente = [(340, 200)] #posicion inicial de la serpiente
direccion = (Tamaño, 0) #direccion inicial

Comida = (
    random.randrange(0, 700, Tamaño),
    random.randrange(0, 400, Tamaño)
) #genera la comida aleatoriamente

while Game_on:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            Game_on = False

        if event.type == pygame.KEYDOWN:

            #controla el movimiento de la serpiente
            if event.key == pygame.K_UP and direccion != (0, Tamaño):
                direccion = (0, -Tamaño)

            elif event.key == pygame.K_DOWN and direccion != (0, -Tamaño):
                direccion = (0, Tamaño)

            elif event.key == pygame.K_LEFT and direccion != (Tamaño, 0):
                direccion = (-Tamaño, 0)

            elif event.key == pygame.K_RIGHT and direccion != (-Tamaño, 0):
                direccion = (Tamaño, 0)

    screen.fill((20, 20, 20))

    cabeza = (
        serpiente[0][0] + direccion[0],
        serpiente[0][1] + direccion[1]
    ) #calcula la nueva posicion de la cabeza

    serpiente.insert(0, cabeza) #añade la nueva cabeza

    if cabeza == Comida: #comprueba si la serpiente come

        Comida = (
            random.randrange(0, 700, Tamaño),
            random.randrange(0, 400, Tamaño)
        ) #genera una nueva comida

    else:
        serpiente.pop() #elimina la ultima parte si no come

    pygame.draw.rect(
        screen,
        (255, 0, 0),
        (Comida[0], Comida[1], Tamaño, Tamaño)
    ) #dibuja la comida

    for parte in serpiente:
        pygame.draw.rect(
            screen,
            (50, 150, 255),
            (parte[0], parte[1], Tamaño, Tamaño)
        ) #dibuja la serpiente

    pygame.display.update()
    reloj.tick(10)

pygame.quit()
