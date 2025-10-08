import pygame
import math
from datetime import datetime

#Skærm
pygame.init()
screen = pygame.display.set_mode((800, 800))
screen.fill((255,255,255))

#Variabler - Clock
clock = pygame.time.Clock()

#Variabler - Farver 
sort = (0,0,0)
hvid = (255,255,255)
brun = (102,51,0)
lys_groen = (0,153,76)
lys_blaa = (34,213,226)
moerk_groen = (0,102,52)
moerk_blaa = (10,48,124)
gul = (242,161,21)
roed = (220,50,50)

#Variabler - Urskive
centrum = (400,400)
radius = 200

#Variabler - Sol/måne
indre_punkt_s = 44 #indre punkt (solståle)
ydre_punkt_s  = 60 #ydre punkt (solstråle)
cirkel_afstand = 400 # Afstand til sol/måne

#Himmel dagslys
pygame.draw.rect(screen, (lys_blaa), (0,0,800,400))

#Græs-ellipse
pygame.draw.ellipse(screen, (lys_groen), (0,300,800,200), 0) #Indre lag
pygame.draw.ellipse(screen, (sort), (0,300,800,200), 2) #Ydre markering

#Træ i venstre side
pygame.draw.polygon(screen, (moerk_groen), [(100,300),(200,300),(150,200)], 0) #Trætop indre lag
pygame.draw.polygon(screen, (sort), [(100,300),(200,300),(150,200)], 2) #Trætop ydre markering
pygame.draw.rect(screen, (brun), (140,300,20,30),0) #Træstamme indre lag
pygame.draw.rect(screen, (sort), (140,300,20,30),2) #Træstamme ydre markering

#Træ i højre side
pygame.draw.polygon(screen, (moerk_groen), [(700,300),(600,300),(650,150)], 0) #Trætop indre lag
pygame.draw.polygon(screen, (sort), [(700,300),(600,300),(650,150)], 3) # Trætop ydre markering
pygame.draw.rect(screen, (brun), (640,300,20,30),0) #Træstamme indre lag
pygame.draw.rect(screen, (sort), (640,300,20,30),2) #Træstamme ydre markering

#Nattehimmel
pygame.draw.rect(screen, (moerk_blaa), (0,400,800,400))

#Gemmer kopi af øverste skærmhalvdel
omraade = pygame.Rect(0, 0, 800, 400) #Definerer område som skal kopieres
top_kopi = screen.subsurface(omraade).copy() #Gemmer området

#Sky-ellipse
pygame.draw.ellipse(screen, (hvid), (0,300,800,200), 0) #Ellipse indre
pygame.draw.ellipse(screen, (sort), (0,300,800,200), 2) #Ellipse ydre

#Indsætter kopi af øverste skærmhalvdel
screen.blit(top_kopi, (0,0))

#Tegner linje, som adskiller midte
pygame.draw.line(screen, (sort), (0,400), (800,400), 2)

#Urskive - Indre
pygame.draw.circle(screen,(hvid),(centrum),200,0)

#Urskive - Ydre markering
pygame.draw.circle(screen,(sort),(centrum),200,13)

#Minut-markeringer i urskiven
for minut in range(60):
    vinkel = math.radians(minut * 6)

    ydre_punkt = radius - 5                 
    indre_punkt = radius - 25                

    xy_1 = centrum[0] + ydre_punkt * math.cos(vinkel), centrum[1] + ydre_punkt * math.sin(vinkel)
    xy_2 = centrum[0] + indre_punkt * math.cos(vinkel), centrum[1] + indre_punkt * math.sin(vinkel)

    pygame.draw.line(screen, (sort), (xy_1), (xy_2), 4)

#Time-markeringer i urskiven
for time in range(12):
    vinkel = math.radians(time * 30)

    ydre_punkt = radius - 5                 
    indre_punkt = radius - 40                

    xy_1 = centrum[0] + ydre_punkt * math.cos(vinkel), centrum[1] + ydre_punkt * math.sin(vinkel)
    xy_2 = centrum[0] + indre_punkt * math.cos(vinkel), centrum[1] + indre_punkt * math.sin(vinkel)

    pygame.draw.line(screen, (sort), (xy_1), (xy_2), 7)

#Gemmer kopi af skærm
kopi = screen.copy()

#Holder display kørende
pygame.display.flip()
while True:
    
    #Indsætter kopi af skærm fra tidligere
    screen.blit(kopi, (0,0))

    #Definerer variabler for tid
    tid_nu = datetime.now()

    mikro = tid_nu.microsecond
    sekund = tid_nu.second
    minut = tid_nu.minute
    time = tid_nu.hour
    sekund_glidende = sekund + mikro / 1_000_000

    glidende_sek_vinkel = math.radians(sekund_glidende* 6 - 90)
    vinkel_sek = math.radians(sekund * 6 - 90)
    vinkel_min = math.radians(minut * 6 + sekund * 0.1 - 90)
    vinkel_time = math.radians(time * 30 + minut * 0.5 - 90)

    #Tegner sekundviser
    ydre_punkt = (centrum[0] + (radius - 50) * math.cos(vinkel_sek), centrum[1] + (radius - 50) * math.sin(vinkel_sek))
    indre_punkt  = (centrum[0] - 5 * math.cos(vinkel_sek), centrum[1] - 5 * math.sin(vinkel_sek))
    pygame.draw.line(screen, (roed), indre_punkt, ydre_punkt, 3)

   #Tegner minutviser
    ydre_punkt = (centrum[0] + (radius - 60) * math.cos(vinkel_min), centrum[1] + (radius - 60) * math.sin(vinkel_min))
    indre_punkt  = (centrum[0] - 5 * math.cos(vinkel_min), centrum[1] - 5 * math.sin(vinkel_min))
    pygame.draw.line(screen, (sort), indre_punkt, ydre_punkt, 7)

    #Tegner timeviser
    ydre_punkt = (centrum[0] + (radius - 90) * math.cos(vinkel_time), centrum[1] + (radius - 90) * math.sin(vinkel_time))
    indre_punkt  = (centrum[0] - 5 * math.cos(vinkel_time), centrum[1] - 5 * math.sin(vinkel_time))
    pygame.draw.line(screen, (sort), indre_punkt, ydre_punkt, 9)

    #Lille cirkel i centrum af urskiven
    pygame.draw.circle(screen,(sort),(centrum),10)

    #Centrum af sol/måne
    cirkel_centrum = (centrum[0] + (cirkel_afstand - 90) * math.cos(glidende_sek_vinkel), centrum[1] + (cirkel_afstand - 90) * math.sin(glidende_sek_vinkel))

    #Sol der cirkulerer om urskiven
    if sekund >= 45 or sekund <= 15:
   
        pygame.draw.circle(screen, (gul), cirkel_centrum, 40, 0) #Sol indre
        pygame.draw.circle(screen, (sort), cirkel_centrum, 40, 3) #Sol ydre markering 
    
    #Solstråler som følger solen
        for solstraale in range(9):
            v_straale = math.radians(solstraale * 40)

            xy_1 = (cirkel_centrum[0] + indre_punkt_s * math.cos(v_straale), cirkel_centrum[1] + indre_punkt_s * math.sin(v_straale))
            xy_2 = (cirkel_centrum[0] + ydre_punkt_s * math.cos(v_straale), cirkel_centrum[1] + ydre_punkt_s * math.sin(v_straale))

            pygame.draw.line(screen, (sort), xy_1, xy_2, 4) #Tegner solstråler

    #Måne der cirkulerer om urskiven
    elif sekund > 15 and sekund < 45:
            
            pygame.draw.circle(screen, (hvid), cirkel_centrum, 40, 0) #Måne indre
            pygame.draw.circle(screen, (sort), cirkel_centrum, 40, 4) #Måne ydre markering
            pygame.draw.circle(screen, (sort), (cirkel_centrum[0] - 5, cirkel_centrum[1] - 16), 8, 2) #Månekrater 
            pygame.draw.circle(screen, (sort), (cirkel_centrum[0] + 15, cirkel_centrum[1] + 8), 13, 2) #Månekrater 
            pygame.draw.circle(screen, (sort), (cirkel_centrum[0] - 18, cirkel_centrum[1] + 5), 5, 2) #Månekrater 

    pygame.display.flip()
    clock.tick(60)  

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()