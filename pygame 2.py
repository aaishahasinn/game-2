import pygame, random

pygame.init()

screen = pygame.display.set_mode((500,400))
pygame.display.set_caption("try not to hit the wall.")

#font
font=pygame.font.SysFont(None, 40)

#meesages
messages=[
    "ouch-!",
    "wall says NO!🙀",
    "STOP-",
    "boom 🎉",
    "sorry wall!",
    "again?!",
    "watch out-!",
    "hey-",
    "haha!🤣"
]

#colors
colors=[
    pygame.Color("red"),
    pygame.Color("blue"),
    pygame.Color("yellow"),
    pygame.Color("green"),
    pygame.Color("purple"),
    pygame.Color("orange"),
]

#box
box=pygame.Rect(100,100,30,20)
dx, dy = 3, 3

#bg + text
bg_color=pygame.Color("black")
text=" "
text_surface=None

clock=pygame.time.Clock()
running=True

while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False

    #move box
    box.x +=dx
    box.y +=dy

    #hit wall --> change bg and text
    if box.left <= 0 or box.right >= 500:
        dx =- dx
        bg_color=random.choice(colors)
        text=random.choice(messages)
        text_surface=font.render(text, True, pygame.Color("white"))

    if box.top <= 0 or box.bottom >= 400:
        dy =- dy
        bg_color=random.choice(colors)
        text=random.choice(messages)
        text_surface=font.render(text, True, pygame.Color("white"))

    #draw
    screen.fill(bg_color)
    pygame.draw.rect(screen, pygame.Color("white"),box)

    #center text
    if text_surface:
        rect=text_surface.get_rect(center=(250,200))
        screen.blit(text_surface,rect)

    pygame.display.update()
    clock.tick(120)

pygame.quit()






