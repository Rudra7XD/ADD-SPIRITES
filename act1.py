import pygame
import random

pygame.init()
sprite_color_change_event = pygame.USEREVENT + 1
background_color_change_event = pygame.USEREVENT + 2


blue = pygame.Color('blue')
light_blue = pygame.Color('lightblue')
red = pygame.Color('red')


yellow = pygame.Color('yellow') 
green = pygame.Color('green')
black = pygame.Color('black')   
grey = pygame.Color('grey')

class sprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.velocity = [random.randint(-3, 3), random.randint(-3, 3)]

    def update(self):
        self.rect.move_ip(self.velocity)
        boundary_hit = False
        if self.rect.left < 0 or self.rect.right > 800:
            boundary_hit = True

        if self.rect.top < 0 or self.rect.bottom > 600:
            boundary_hit = True    

        if boundary_hit:
            pygame.event.post(pygame.event.Event(sprite_color_change_event)) 
            pygame.event.post(pygame.event.Event(background_color_change_event))  
    def change_background_color():
        global background_color
        background_color = random.choice([blue, light_blue, red, yellow, green, black, grey])

all_sprites_list = pygame.sprite.Group()
sp1 = sprite(blue, 20, 20)
sp1.rect.x = 100
sp1.rect.y = 100        

all_sprites_list.add(sp1)           

screen = pygame.display.set_mode([800, 600])
pygame.display.set_caption('Sprite Color Change on Boundary Hit')
background_color = blue
screen.fill(background_color)

clock = pygame.time.Clock()


while not exit :
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit = True
        elif event.type == sprite_color_change_event:
            sp1.image.fill(random.choice([blue, light_blue, red, yellow, green, black, grey]))
        elif event.type == background_color_change_event:
            sprite.change_background_color()

all_sprites_list.update()
screen.fill(background_color)
all_sprites_list.draw(screen)

pygame.display.flip()

clock.tick(300)


pygame.quit()