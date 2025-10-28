import pygame
import time
import random
pygame.font.init()
WIDTH,HIGHT=1200,700
PWIDTH,PHEIGHT=100,100
PLYV=10
STARw=20
STARh=40
STARv=5
FONT=pygame.font.SysFont("comicsans",60)
WIN=pygame.display.set_mode((WIDTH,HIGHT))
pygame.display.set_caption("Space DOT")
bg=pygame.transform.scale(pygame.image.load("jjj.jpg"),(WIDTH,HIGHT))
surra=pygame.transform.rotate(pygame.transform.scale(pygame.image.load("RL yellow pl.png"),(PWIDTH,PHEIGHT)),90)
SPIDERnigga=pygame.transform.scale(pygame.image.load("STARRR.png"),(STARw,STARh))
def draw(player,ET,STARS):
    WIN.blit(bg,(0,0))
    WIN.blit(surra,(player.x,player.y))
    for STAR in STARS :
        WIN.blit(SPIDERnigga,(STAR.x,STAR.y))
    timeT=FONT.render(f"Time : {round(ET)}",1,"white")
    WIN.blit(timeT,(10,10))
    pygame.display.update()
def main():
    run=True
    player =pygame.Rect(200,HIGHT-PHEIGHT-50,PWIDTH,PHEIGHT)
    clock=pygame.time.Clock()
    ST=time.time()
    ET=0
    STARinc = 2000
    STARc = 0
    STARS=[]
    hit=False
    while run:
        STARc += clock.tick(60)
        ET=time.time()-ST
        if STARc>STARinc:
            for _ in range(3):
                STARx=random.randint(0,WIDTH-STARw)
                STAR=pygame.Rect(STARx,STARh,STARw,STARh)
                STARS.append(STAR)
            STARinc=max(200,STARinc-50)
            STARc = 0
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run=False
                break
        K=pygame.key.get_pressed()
        if K[pygame.K_LEFT] and player.x-PLYV>=-0:
            player.x-= PLYV
        if K[pygame.K_RIGHT]and player.x+PLYV+PWIDTH<=WIDTH:
            player.x+= PLYV
        for STAR in STARS[:]:
            STAR.y+=STARv
            if STAR.y >HIGHT:
                STARS.remove(STAR)
            elif STAR.y+STAR.height>=PHEIGHT and STAR.colliderect(player):
                STARS.remove(STAR)
                hit=True
                break
        if hit:
            LOT=FONT.render("GAME OVER",1,"white")
            WIN.blit(LOT,(WIDTH/2-LOT.get_width()/2,HIGHT/2-LOT.get_height()/2))
            pygame.display.update()
            pygame.time.delay(4000)
            break
        draw(player,ET,STARS)
    pygame.quit()
if __name__ == "__main__":
    main()