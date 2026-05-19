import pygame
pygame.init()
display=pygame.display.set_mode((700,500))
pygame.display.set_caption("basic display")
run=True
while run:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
    pygame.draw.polygon(display,(0,0,255),[(350,250),(200,400),(500,400)])
    pygame.display.update()
pygame.quit()
