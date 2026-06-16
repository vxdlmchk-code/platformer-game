import pygame 
from .character import Character

class Hero(Character):
    def __init__(self, width, height, image_name, x, y, speed):
        Character.__init__(self, width, height, image_name, x, y, speed)
        self.LIST_RUN = self.create_animation_list("hero/run", 6)
        self.LIST_RUN_LEFT = self.create_animation_list("hero/run", 6, flip_x= True)
        
        self.LIST_JUMP = self.create_animation_list("hero/jump", 2)
        self.LIST_JUMP_LEFT = self.create_animation_list("hero/jump", 2, flip_x= True)
        
        self.LIST_BREATH = self.create_animation_list("hero/breath", 11)
        
        self.IS_HOLD_BLASTER = False
        self.SHOOTING_RUN = self.create_animation_list("hero/shooting_run", 6)
        self.SHOOTING_RUN_LEFT = self.create_animation_list("hero/shooting_run", 6, flip_x= True)
    def move(self):
        self.check_collision()
        self.LIST_KEYS = pygame.key.get_pressed()
        if self.LIST_KEYS[pygame.K_d] and self.CAN_MOVE_RIGHT:
            self.X += self.SPEED
            self.DIRECTION = "right"
            if self.IS_HOLD_BLASTER == True:
                self.play_animation(time = 5, max_count = 29, list_image= self.SHOOTING_RUN, list_image_left = self.SHOOTING_RUN_LEFT)
            else:
                self.play_animation(time = 5, max_count = 29, list_image= self.LIST_RUN, list_image_left = self.LIST_RUN_LEFT)
        elif self.LIST_KEYS[pygame.K_a] and self.CAN_MOVE_LEFT:
            self.X -= self.SPEED
            self.DIRECTION = "left"
            if self.IS_HOLD_BLASTER == True:
                self.play_animation(time = 5, max_count = 29, list_image= self.SHOOTING_RUN, list_image_left = self.SHOOTING_RUN_LEFT)
            else:
                self.play_animation(time = 5, max_count = 29, list_image= self.LIST_RUN, list_image_left = self.LIST_RUN_LEFT)
        elif self.JUMP_COUNTER == 0 and self.CAN_MOVE_DOWN == False:
            self.play_animation(time= 15, max_count= 164, list_image= self.LIST_BREATH)
        if self.CAN_MOVE_DOWN:
            self.Y += self.SPEED
            if self.DIRECTION == "right":
                self.IMAGE = self.LIST_JUMP[1]
            else:
                self.IMAGE = self.LIST_JUMP_LEFT[1]
        self.jump()
    def jump(self):
        if self.LIST_KEYS[pygame.K_SPACE] and self.CAN_MOVE_DOWN == False:
            self.JUMP_COUNTER = 23
        if self.JUMP_COUNTER > 0:
            self.JUMP_COUNTER -= 1
            self.Y -= 6
            if self.DIRECTION == "right":
                self.IMAGE = self.LIST_JUMP[1]
            else:
                self.IMAGE = self.LIST_JUMP_LEFT[1]
    





hero = Hero(width=80, height=80, image_name="hero.png", x= 100, y= 100, speed= 4)
