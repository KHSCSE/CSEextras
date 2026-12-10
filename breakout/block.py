import pygame, random

class Block:
    def __init__(self):
        w, h = pygame.display.get_surface().get_size()
        # size = random
        # x = random
        # y = random in top part of screen
        r = random.randint(0,255)
        g = random.randint(0,255)
        b = random.randint(0,255)
        self.col = (r,g,b)


        
    
    def draw(self, screen):
        # rectangle: screen, color, (x, y, width, height)
        pass
        
    

