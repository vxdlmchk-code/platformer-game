from .character import Character
from .map import map


class FlyEnemy(Character):
    def __init__(self, width, height, x, y, speed, finish_x):
        Character.__init__(self, width, height, "enemy1/fly/0.png", x, y, speed)# задаємо спрайт для літаючого ворога
        self.FLYING_IMAGE = self.create_animation_list(folder_name = "enemy1/fly", count_image = 2)# задаємо анімацію для літаючого ворога
        self.FLYING_IMAGE_LEFT = self.create_animation_list(folder_name = "enemy1/fly", count_image= 2,flip_x = True)# задаємо анімацію для літаючого ворога вліво
        
        self.FINISH_X = finish_x # задаємо координату, до якої літатиме ворог
        self.START_POINT = x # задаємо початкову координату


    def flying(self):# метод для руху літаючого ворога
        if self.DIRECTION == "right":# якщо рух праворуч то + швидкість
            self.X += self.SPEED
            if self.X >= self.FINISH_X:# якщо ворог у кінцевій точі змінюємо напрямок
                self.DIRECTION = "left"
        else:
            self.X -= self.SPEED# інакше - швидкість
            if self.X <= self.START_POINT:# знову змінюємо напрямок
                self.DIRECTION = "right"
        self.play_animation(15, 29, self.FLYING_IMAGE, self.FLYING_IMAGE_LEFT) # анімація)))

    def animation(self):
        self.flying()


fly_enemy1 = FlyEnemy(140, 140, 300, 150, 3, 1000)
map.ENEMY_LIST.append(fly_enemy1)