import pygame
WIDTH = 500
HEIGHT = 700
SIZE = (WIDTH, HEIGHT)
FPS = 60

BLACK = (0,0,0)
WHITE = (255,255,255)
RED = (200,56,45)
BTN_COLOR1 = (152,75,123)
BTN_COLOR2 = (152,189,123)

PLACE = [
    '0000000000',
    '0--------0',
    '0----0---0',
    '0-----0--0',
    '0--0--0--0',
    '0----0---0',
    '00000000-0'
]

pygame.init()

main_window = pygame.display.set_mode(SIZE)
clock = pygame.time.Clock()

class Button:
    def __init__(self, x,y,text, w=200, h=75, color=BTN_COLOR1):
        self.rect = pygame.Rect(x,y,w,h)
        self.color = color
        self.text = pygame.font.SysFont('Monospace', 22).render(text, True, (0,0,0))
    def reset(self):
        pygame.draw.rect(main_window, self.color, self.rect)
        main_window.blit(self.text, (self.rect.centerx - self.text.get_width() // 2, self.rect.centery  - self.text.get_height()//2 ))
    def change_color(self, color):
        self.color = color

class Area:
    def __init__(self, x, y, width=50, height=50, color = WHITE):
        self.obj = pygame.Surface((width,height))
        self.obj.fill(color)
        self.rect = self.obj.get_rect()
        self.rect.x, self.rect.y = x,y
        self.direction = None


    def reset(self):
        main_window.blit(self.obj, self.rect)


    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a] and self.rect.x > 0:
            self.direction = 'left'
            self.rect.x-=10
        elif keys[pygame.K_d] and self.rect.right < WIDTH:
            self.direction = 'right'
            self.rect.x+=10
        elif keys[pygame.K_w] and self.rect.y > 0:
            self.direction = 'top'
            self.rect.y-=10
        elif keys[pygame.K_s] and self.rect.y < HEIGHT - self.obj.get_height():#self.rect.bottom < HEIGHT:
            self.direction = 'bottom'
            self.rect.y+=10


    def collide(self, obj):
        return self.rect.colliderect(obj.rect)


def main():
    sprite  = Area(50,50)

    blocks = []
    x,y =0,0
    for row in PLACE:
        for i in row:
            if i == '-':
                x+=50
            else:
                enemy = Area(x,y,50,50,RED)
                blocks.append(enemy)
                x+= 50
        x = 0
        y += 50
    game = True
    while game:
        main_window.fill(BLACK)
        sprite.reset()
        sprite.update()
        for enemy in blocks:
            enemy.reset()
            if sprite.collide(enemy):
                if sprite.direction == 'right':
                    sprite.rect.x -= 10
                if sprite.direction == 'left':
                    sprite.rect.x += 10
                if sprite.direction == 'top':
                    sprite.rect.y += 10
                if sprite.direction == 'bottom':
                    sprite.rect.y -= 10
    
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                game = False
        pygame.display.flip()
        clock.tick(FPS)
    quit()

def start():
    x, y = WIDTH // 2 - 100, 200
    text= ['START','EXIT']
    btns = []
    for i in range(len(text)):
        btn = Button(x,y,text[i])
        btns.append(btn)
        y += 125

    running = True
    while running:
        main_window.fill(WHITE)
        for btn in btns:
            btn.reset()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                quit()
            if event.type == pygame.MOUSEMOTION:
                x,y = event.pos
                for btn in btns:
                    if btn.rect.collidepoint(x,y):
                        btn.change_color(BTN_COLOR2)
                    else:
                        btn.change_color(BTN_COLOR1)
            if event.type == pygame.MOUSEBUTTONDOWN:
                x,y = event.pos
                for i in range(len(btns)):
                    if btns[i].rect.collidepoint(x,y):
                        if i==0:
                            running = False
                            main()
                        elif i == 1:
                            running = False
                            quit()

        pygame.display.update()
        clock.tick(FPS)

start()
