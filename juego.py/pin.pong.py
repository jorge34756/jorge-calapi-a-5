from pygame import *

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed, wight, height):
        super().__init__()
        self.image = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update_r(self):
        keys = keys.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y += self.speed
        if keys[K_UP] and self.rect.y < wind_heigth - 80:
            self.rect.y -= self.speed
                