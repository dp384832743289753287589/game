import pygame
import time
import random
#credits to  Anastassiya Motokhova for icon
pygame.init()
pygame.font.init()
pygame.display.set_caption("DodgeBullets")
enemyhealth=100
playerhealth=100
enemybulletstate="ready"
playerDead=False
Score=0
screen=pygame.display.set_mode((500,400))
run=True
clock=pygame.time.Clock()
icon=pygame.image.load('dodgebulletsfolder/watermelon.png')
pygame.display.set_icon(icon)
FPS=65
playerimg=pygame.image.load('dodgebulletsfolder/watermelon.png')
playerX=200
playerY=200
font=pygame.font.SysFont("Arial",25,bold=True)
enemyimg=pygame.image.load('dodgebulletsfolder/angry.png')
enemyX=random.randint(0,460)
enemyY=30
enemyspeed=4
bulletimg=pygame.image.load('dodgebulletsfolder/bullet.png')
bulletX=playerX-7
bulletY=playerY-25
bulletYchange=10
bullet_state="ready"
# "ready" - you can't see the bullet on the screen
# "fire" - the bullet is currently moving
enemybulletimg=pygame.image.load('dodgebulletsfolder/bullet.png')
enemybulletX=enemyX+7
enemybulletY=enemyY+25
enemybulletYchange=15
button_rect = pygame.Rect(200, 150, 100, 50)  # Button rectangle
def startingscreen():
    button_text=pygame.font.SysFont("Arial", 30).render("START", True, (255, 255, 255))
    game_text=pygame.font.SysFont("Arial", 50).render("DodgeBullets", True, (255, 0, 0))
    global button_rect
    screen.fill((0, 0, 0))
    pygame.draw.rect(screen, (0, 0, 255), button_rect)  # Draw the button rectangle
    screen.blit(button_text, (button_rect.x + 2, button_rect.y + 10))  # Draw the button text
    screen.blit(game_text, (100, 50))  # Draw the game title
    pygame.display.update()
startgame=False 
button_rect==((0, 0, 255))  # Fill the button rectangle with blue color
while not startgame:
    startingscreen()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left mouse button
                mouse_x, mouse_y = event.pos
                if button_rect.collidepoint(mouse_x, mouse_y):
                    startgame = True
def character(x,y):
    screen.blit(playerimg,(x,y))
def enemy(x,y):
    screen.blit(enemyimg,(x,y))
def enemybullet(x,y):
    global enemybulletstate
    enemybulletstate="fire"
    screen.blit(enemybulletimg,(x,y)) 
def enemybulletcollision(enemybulletX, enemybulletY, playerX, playerY):
    distance = ((enemybulletX - playerX) ** 2 + (enemybulletY - playerY) ** 2) ** 0.5
    if distance < 27:
        return True
    else:
        return False

def text(text,font,text_col,x,y):
    img=font.render(text,True,text_col)
    screen.blit(img,(x,y))
def fire_bullet(x,y):
    global bullet_state
    bullet_state="fire"
    screen.blit(bulletimg,(x+10,y+10))
def isCollision(enemyX, enemyY, bulletX, bulletY):
    distance = ((enemyX - bulletX) ** 2 + (enemyY - bulletY) ** 2) ** 0.5
    if distance < 27:
        return True
    else:
        return False
    distance = ((enemyX - bulletX) ** 2 + (enemyY - bulletY) ** 2) ** 0.5

while run and startgame:
    screen.fill((0, 0, 255)) 
    text("Score:"+str(Score),font,"green",(10),(10))
    text("press SPACEBAR",font,"red",30,30) 
    text("ENEMY HEALTH:"+str(enemyhealth),font,"red",10,90) 
    text("PLAYER HEALTH:"+str(playerhealth),font,"red",10,110)
    for event in pygame.event.get():
        bulletX=playerX-7
        bulletY=playerY-25
        if event.type==pygame.QUIT:
           run=False
    
    character(playerX,playerY)
    enemydead=False
    enemy(enemyX,enemyY)
    if pygame.key.get_pressed()[pygame.K_SPACE] and bullet_state=="fire":
        fire_bullet(bulletX, bulletY)

    if pygame.key.get_pressed()[pygame.K_w] and playerY<400 and playerY>0:
        playerY-=1.5
    elif playerY>=400:
        playerY=375
    elif playerY<=0:
        playerY=10
    if pygame.key.get_pressed()[pygame.K_s] and playerY<400 and playerY>0:
        playerY+=1.5
    elif playerY>=400:
        playerY=390
    elif playerY<=0:
        playerY=10

    if pygame.key.get_pressed()[pygame.K_a] and playerX<500 and playerX>0:
        playerX-=1.5
    elif playerX>=500:
        playerX=480
    elif playerX<=0:
        playerX=10
    if pygame.key.get_pressed()[pygame.K_d] and playerX<500 and playerX>0:
        playerX+=1.5
    elif playerX>=500:
        playerX=480
    elif playerX<=0:
        playerX=10
    enemyX+=enemyspeed
    if enemyX <= 0 or enemyX >= 450:
        enemyspeed *= -1
        enemyY += 10
    if pygame.key.get_pressed()[pygame.K_SPACE] and bullet_state == "ready":
        bullet_state = "fire"
        bulletX = playerX-7
        bulletY = playerY - 25
    

    # Draw and move bullet if it's fired
    if enemybulletstate == "ready":
        enemybulletX = enemyX + 7
        enemybulletY = enemyY + 25
        enemybullet(enemybulletX, enemybulletY)
    if enemybulletstate == "fire":
        enemybullet(enemybulletX, enemybulletY)
        enemybulletY += enemybulletYchange
        if enemybulletY >= 400:
            enemybulletstate = "ready"
    if bullet_state == "fire":
        fire_bullet(bulletX, bulletY)
        bulletY -= bulletYchange
        if bulletY <= 0:
            bullet_state = "ready"
    collison= isCollision(enemyX, enemyY, bulletX, bulletY)
    enemycollision=enemybulletcollision(enemybulletX, enemybulletY, playerX, playerY)
    if collison:
        bulletY = playerY - 25
        bullet_state = "ready"
        enemyY = 30
        Score += 1
        enemyhealth-=10
        enemyX=random.randint(0,460)
    if enemycollision:
        enemybulletX = enemyX + 7
        enemybulletY = enemyY + 25
        enemybulletstate = "ready"
        playerX-=random.randint(0, 20)
        playerhealth-=10
        if playerhealth<=0:
            text("YOU LOSE!", font, "red", 200, 200)
            text("SCORE:"+str(Score), font, "green", 200, 250)

            pygame.display.update()
            time.sleep(2)
            run = False
    if enemyhealth <= 0:
        text("SCORE:"+str(Score), font, "green", 200, 250)
        enemydead=True
    if enemydead:
        text("YOU WIN!", font, "green", 200, 200)
        pygame.display.update()
        time.sleep(5)
        run = False
    clock.tick(FPS)
    pygame.display.update()
pygame.quit()
