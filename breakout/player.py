import pygame
from block import Block

# this class will **inherit** from Block
class Player(Block):
    def __init__(self):
        w, h = pygame.display.get_surface().get_size()
        # width = 100, height = 20
        # x = center of screen
        # y = about 80% down 
        # col = black
        

    # no draw needed! it will inherit from Block!