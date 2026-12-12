import pygame
import random

Game_on=True #para que el juego siga corriendo
Iniciar= False
perder=False 
Tamaño=20 #tamaño de pixeles de la serpiente
Puntuacion=0
Record=0
velocidad=10
Dificultad=""
ganar=False
pygame.init()

screen = pygame.display.set_mode((700, 400)) #el tamaño de la pantalla

texto=pygame.font.SysFont("Arial", 20) #para el texto de la pantalla

Titulo=texto.render("¡¡¡ BIENVENIDO AL JUEGO DE LA SERPIENTE !!!",True,(255,255,255))

objetivo=texto.render(" Tienes que recolectar la mayor cantidad de puntos posibles. ¡¡ SUERTE !!",True,(255,255,0))

posobjetivos=objetivo.get_rect(center=(350,90))

mensaje=texto.render("Seleccione dificultad: 1,2,3",True,(25,255,255)) #mensaje de inicio

msj_movimento=texto.render("Para moverse ↑ ↓ → ← o W A S D",True,(255,255,255))

mnsjlose=texto.render("Perdiste :(",True,(255,255,255))

msj_victoria=texto.render("¡¡¡ GANASTE !!!",True,(255,255,255)) 

msj_opciones=texto.render("R para reiniciar\ ESC para salir",True,(0,200,200))

posopciones=msj_opciones.get_rect(center=(350,230))
posvictoria=msj_victoria.get_rect(center=(350,160))

facil=texto.render("1 - Facil",True,(0,255,0))

normal=texto.render("2 - Normal",True,(255,255,0))

dificil=texto.render("3 - muy dificil",True,(255,0,0))

posfacil=facil.get_rect(center=(350,180))

posnormal=normal.get_rect(center=(350,220))

posdificil=dificil.get_rect(center=(350,260))

posicion_Titulo=Titulo.get_rect(center=(350,60))

posicion_msjmove=msj_movimento.get_rect(center=(350, 330))

posicion_mnsjlose=mnsjlose.get_rect(center=(350, 170))

posicion_mensaje=mensaje.get_rect(center=(350, 120))

reloj=pygame.time.Clock() #para controlar los fps

Tamaño=20 #tamaño de pixeles de la serpiente

serpiente=[(340,200)]

Comida=(random.randrange(0,700,Tamaño),random.randrange(0,400,Tamaño)) #para la comida de la serpiente

while Comida in serpiente:
    Comida=(random.randrange(0,700,Tamaño),random.randrange(0,400,Tamaño)) 

direccion=(Tamaño,0) #la dirección inicial de la serpiente

while Game_on: #para mantener el juego corriendo

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            Game_on=False  #hasta que se cierre la ventana

        if event.type == pygame.KEYDOWN: #para el movimiento de la serpiente y lee las flechas del teclado
            if (perder==True or ganar== True) and event.key == pygame.K_ESCAPE:
                Game_on= False
           
            if (perder == True or ganar == True) and event.key == pygame.K_r: #reiniciar con la tecla R 
                perder= False
                ganar=False
                Iniciar = True
                Puntuacion=0
                serpiente=[(340,200)]
                direccion=(Tamaño,0)
                Comida=(random.randrange(0,700,Tamaño),random.randrange(0,400,Tamaño))
                while Comida in serpiente:
                    Comida=(random.randrange(0,700,Tamaño),random.randrange(0,400,Tamaño))

            if Iniciar== False:
                if event.key==pygame.K_1:
                    velocidad= 5
                    Dificultad="Facil" 
                    Iniciar= True
                elif event.key==pygame.K_2:
                 velocidad= 10
                 Dificultad="Normal" 
                 Iniciar= True
                elif event.key==pygame.K_3:
                    velocidad= 25
                    Dificultad="Dificil" 
                    Iniciar= True
            if Iniciar == True and perder==False and ganar== False:
                print(pygame.key.name(event.key))  #el movimiento 

                if (event.key==pygame.K_UP or event.key==pygame.K_w) and direccion!=(0,Tamaño):
                    direccion=(0,-Tamaño)

                if (event.key==pygame.K_DOWN or event.key==pygame.K_s) and direccion!=(0,-Tamaño):
                    direccion=(0,Tamaño)

                if (event.key==pygame.K_LEFT or event.key==pygame.K_a) and direccion!=(Tamaño,0):
                    direccion=(-Tamaño,0)

                if (event.key==pygame.K_RIGHT or event.key==pygame.K_d) and direccion!=(-Tamaño,0):
                    direccion=(Tamaño,0)

    #dibujar la serpiente
    if Iniciar == True and perder==False and ganar== False:

        cabeza=serpiente[0]
        x=cabeza[0]+direccion[0]
        y=cabeza[1]+direccion[1]

        if x<0 or x>700-Tamaño or y<0 or y>400-Tamaño or (x,y) in serpiente: # para los limites del juego
            perder=True
    
        else:
            serpiente.insert(0, (x, y))

            if (x,y) == Comida: # el contador de la puntuación y el record
                Puntuacion += 1
                
                if Puntuacion > Record:
                    Record = Puntuacion
                if len(serpiente)==(700//Tamaño)*(400//Tamaño):
                    ganar=True
                else:
                    Comida = (random.randrange(0, 700, Tamaño), random.randrange(0, 400, Tamaño)) # para dibujar la comida
                    while Comida in serpiente:
                     Comida = (random.randrange(0, 700, Tamaño), random.randrange(0, 400, Tamaño))
            else: 
                serpiente.pop()  #elimina el último segmento de la serpiente si no ha comido comida

    #nueva posicion de la cabeza de la serpiente
    screen.fill((20, 20, 20)) 

    marcador_record=texto.render("Puntaje más alto: "+str(Record),True,(255,255,0)) # dibuja el record en la pantalla
    screen.blit(marcador_record, (540,10))

    marcador_puntuacion=texto.render("Puntuacion: "+str(Puntuacion),True,(255,255,255)) #dibuja la puntuación en la pantalla
    screen.blit(marcador_puntuacion, (10,10))

    pygame.draw.rect(screen, (255,0,0), (Comida[0],Comida[1],Tamaño,Tamaño)) # dibuja la comida

    for segmento in serpiente:
        pygame.draw.rect(screen, (50, 150, 255), (segmento[0], segmento[1], Tamaño, Tamaño)) #dibuja la serpiente

    if Iniciar == False:
        screen.blit(objetivo,posobjetivos)
        screen.blit(mensaje, posicion_mensaje)
        screen.blit(Titulo, posicion_Titulo ) 
        screen.blit(msj_movimento,posicion_msjmove)
        screen.blit(facil,posfacil)
        screen.blit(normal,posnormal)
        screen.blit(dificil,posdificil)
    
    if perder == True:
        screen.blit(mnsjlose, posicion_mnsjlose)
        screen.blit(msj_opciones,posopciones)
    
    if ganar==True:
        screen.blit(msj_victoria,posvictoria)
        screen.blit(msj_opciones,posopciones)
    pygame.display.flip() 

    reloj.tick(velocidad) #para que el juego corra a 10 ticks por segundo

pygame.quit()