import pygame
from ball import Ball

# setup
w = 600
h = 600
screen = pygame.display.set_mode([w, h])
screen.fill((255, 255, 255))


# initialize the ball
ball = Ball()

# TODO initialize player, blocks


# stay on screen
running = True
while running:
    # move / change
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEMOTION:
            mx, my = event.pos
            # TODO move player (limit vertical movement!)

    ball.move()


    # TODO check collision, ball with block


    # TODO check collision, ball with player



    # draw TODO draw player, blocks
    screen.fill((255, 255, 255))
    ball.draw(screen)
    
    pygame.display.flip()

    
    # delay a moment
    pygame.time.delay(10)


