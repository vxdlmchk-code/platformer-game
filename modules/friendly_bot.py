from .character import Character
from .map import map



class FriendlyBot(Character):
    def __init__(self, width, height, x, y):
        Character.__init__(self, width, height, "friendly_bot/breath/0.png", x, y, 0)
        self.ANIMATION_BREATH = self.create_animation_list("friendly_bot/breath", 2)


    def animation(self):
        self.play_animation(20, 39, self.ANIMATION_BREATH)


friendly_bot = FriendlyBot(80, 80, 1125, 370)
map.ENEMY_LIST.append(friendly_bot)
