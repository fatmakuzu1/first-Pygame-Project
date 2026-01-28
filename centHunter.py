import pygame
import random
#initialize modul
pygame.init()
#create screen
WIDTH = 1000
HEIGHT = 650
display = pygame.display.set_mode((WIDTH ,HEIGHT))

# adding background sound and sound effects
pygame.mixer.music.load("backgroundsound.wav")
pygame.mixer.music.play(-1,0.0)#sonsuz
levelUp = pygame.mixer.Sound("level_up.wav")
getCash = pygame.mixer.Sound("jump.wav")

#FPS
SPEED = 10
clock = pygame.time.Clock()
FPS = 35

#create image
character1 = pygame.image.load("monster-4.png")
character1_coordinate = character1.get_rect()
character1_coordinate.topleft =(WIDTH/2,HEIGHT/2)

cent = pygame.image.load("cent.png")
cent_coordinate = cent.get_rect()
cent_coordinate.topleft =(400,400)

#background image
backgroundImage = pygame.image.load("backImage.jpeg")

#FONT
FONT = pygame.font.SysFont("consolas",40)

# 
level_Changed = True

#SKOR
SCORE = 0

#game loop

is_running = True
while is_running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            is_running = False
    
    display.blit(backgroundImage,(0,0))
    display.blit(character1,character1_coordinate)
    display.blit(cent,cent_coordinate)
    WRITE = FONT.render("Score: "+str(SCORE),True,(255,255,255),(0,0,0),)
    WRITE_RECT = WRITE.get_rect()
    WRITE_RECT.topleft =(10,10)
    
    display.blit(WRITE,WRITE_RECT)
    
    touch = pygame.key.get_pressed()
    if touch[pygame.K_LEFT] and character1_coordinate.left>0:
        character1_coordinate.x -= SPEED
    elif touch[pygame.K_UP] and character1_coordinate.top >0:
        character1_coordinate.y -= SPEED
    elif touch[pygame.K_DOWN] and character1_coordinate.bottom<540:
        character1_coordinate.y +=SPEED
    elif touch[pygame.K_RIGHT] and character1_coordinate.right < WIDTH:
        character1_coordinate.x += SPEED
    
    if character1_coordinate.colliderect(cent_coordinate):
        getCash.play()
        cent_coordinate.x = random.randint(0,WIDTH-32)
        cent_coordinate.y = random.randint(66,530-32)
        SCORE +=1
    #karakter büyütme
    
    if SCORE >=5 and level_Changed:
        levelUp.play()
        old_x, old_y = character1_coordinate.x, character1_coordinate.y
        character1 = pygame.image.load("monster-6.png")
        character1_coordinate = character1.get_rect() 
        character1_coordinate.topleft = ((old_x,old_y))
        level_Changed = False
        
         
    
    
    
    pygame.display.update()
    clock.tick(FPS)











pygame.quit()