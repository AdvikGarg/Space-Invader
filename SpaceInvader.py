import math
import random
import pygame

WIDTH=800
HEIGHT=500
P_START_X=370
P_START_Y=380
E_START_Y_MIN=50
E_START_Y_MAX=150
E_SPEED_X=4
E_SPEED_Y=40
B_SPEED_Y=40
COLLISION_DISTANCE=27

pygame.init()

screen=pygame.display.set_mode((WIDTH,HEIGHT))

pygame.display.set_caption('Space Invader')
icon=pygame.image.load('C:/Users/eratu/Desktop/python projects/Class-37/UFO.png')
background=pygame.image.load('C:/Users/eratu/Desktop/python projects/Class-37/background.png')
pygame.display.set_icon(icon)

playerImg=pygame.image.load('C:/Users/eratu/Desktop/python projects/Class-37/Player.png')
playerX=P_START_X
playerY=P_START_Y
playerX_change=0

enemyImg=[]
enemyX=[]
enemyY=[]
enemyX_change=[]
enemyY_change=[]
num_of_enemies=6

for i in range(num_of_enemies):
    enemyImg.append(pygame.image.load('C:/Users/eratu/Desktop/python projects/Class-37/Enemy2.py.png'))
    enemyX.append(random.randint(0,WIDTH-64))
    
    enemyY.append(random.randint(E_START_Y_MIN,E_START_Y_MAX))
    enemyX_change.append(E_SPEED_X)
    enemyY_change.append(E_SPEED_Y)
    

bulletImg=pygame.image.load('C:/Users/eratu/Desktop/python projects/Class-37/Bullet.png')
bulletX=0
bulletY=P_START_Y
bulletX_change=0
bulletY_change=B_SPEED_Y
bulllet_state='ready'

score_value=0
font=pygame.font.Font('freesansbold.ttf', 34)
textX=10
textY=10

over_font=pygame.font.Font('freesansbold.ttf', 64)

def show_score(x,y):
    score=font.render('Score:'+str(score_value),True,(255,255,255))
    screen.blit(score,(x,y))
    
def game_over_text():
    over_text=over_font.render('GAME OVER!',True,(255,255,255))
    screen.blit(over_text,(200,250))
    
def player(x,y):
    screen.blit(playerImg,(x,y))

def enemy(x,y,i):
    screen.blit(enemyImg[i],(x,y))

def fire_bullet(x,y):
    global bulllet_state
    bulllet_state='fire'
    screen.blit(bulletImg,(x+16,y+10))

def Collision(enemyX,enemyY,bulletX,bulletY):  
    distance=math.sqrt((enemyX-bulletX)**2+(enemyY-bulletY)**2)
    return distance<COLLISION_DISTANCE

running=True
while running:
    screen.fill((0,0,0))
    screen.blit(background,(0,0))
    
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                playerX_change=-5
            if event.key==pygame.K_RIGHT:
                playerX_change=5
            if event.key==pygame.K_SPACE and bulllet_state=='ready':
                bulletX=playerX
                fire_bullet(bulletX,bulletY)
        if event.type==pygame.KEYUP and event.key in [pygame.K_LEFT,pygame.K_RIGHT]:
            playerX_change=0
            
    playerX += playerX_change
    playerX=max(0,min(playerX,WIDTH-64))
    
    for i in range(num_of_enemies):
       if enemyY[i]>340:
            for j in range(num_of_enemies):
               enemyY[j]=2000
            game_over_text()
            break
        
       enemyX[i]+=enemyX_change[i]
       if enemyX[i]<=0 or enemyX[i]>=WIDTH-64:
           enemyX_change[i]*=-1
           enemyY[i]+=enemyY_change[i]
    
       if Collision(enemyX[i],enemyY[i],bulletX,bulletY):
           bulletY=P_START_Y
           bulllet_state='ready'
           score_value+=1
           enemyX[i]=random.randint(0,WIDTH-64)
           enemyY[i]=random.randint(E_START_Y_MIN,E_START_Y_MAX)
           
       enemy(enemyX[i],enemyY[i],i)
    
    if bulletY<=0:
        bulletY=P_START_Y
    elif bulllet_state=='fire':
        fire_bullet(bulletX,bulletY)
        bulletY-=bulletY_change
        
    player(playerX,playerY)
    show_score(textX,textY)
    pygame.display.update()
        
