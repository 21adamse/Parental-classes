import pygame

pygame.init()

WIDTH=600
HEIGHT=400

screen=pygame.display.set_mode((WIDTH,HEIGHT))

class Spaceship(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image=pygame.image.load("R.png")
        self.image=pygame.transform.scale(self.image,(125,103))
        self.rect=self.image.get_rect()
    def update(self,keys_pressed):
        if keys_pressed[pygame.K_UP]:
            self.rect.move_ip(0,-1)
        elif keys_pressed[pygame.K_DOWN]:
            self.rect.move_ip(0,1)
        elif keys_pressed[pygame.K_RIGHT]:
            self.rect.move_ip(1,0)
        elif keys_pressed[pygame.K_LEFT]:
            self.rect.move_ip(-1,0)

ship=Spaceship()
shipgroup=pygame.sprite.Group()
shipgroup.add(ship)
bgimage=pygame.image.load("spacesky.png")

while True:
    screen.blit(bgimage,(0,0))
    shipgroup.draw(screen)
    pressed_keys=pygame.key.get_pressed()
    shipgroup.update(pressed_keys)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit(0)
    pygame.display.update()