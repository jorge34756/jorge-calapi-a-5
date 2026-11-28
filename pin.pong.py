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

    def update_l(self):
        Keys = keys.get_pressed()
        if keys[K_W] and self.rect.Y > 5:
              self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < wind_heigth - 80:
              self.rect.y += self.speed

#DEFINIR VARIABLES DE PANTALLA
back=(200,255,255) #color de fondo
win_width = 600
win_height = 500
window = display.set_mode((win_width,win_height))
window.fill(back) # RELLENAR O PINTAR DE COLOR DE FONDO

#BANDERAS RESPONSABLES POR EL ESTADO DEL JUEGO
game = True
finish = False
clock = time.Clock()
FPS = 60

#CREANDO PELOTA Y PALETAS
racket1 = Player('racket.png', 30, 200, 4, 50, 150)
racket2 = Player('racket.png', 520, 200, 4, 50, 150)
ball = GameSprite('tenis_ball.png', 200, 200, 4, 50, 50)

font.init()
font =  font.Font(None, 35)
lose1 =  font.render('¡EL JUGADOR 1 PIERDE!', True, (180, 0, 0))
lose2 =  font.render('¡EL JUGADOR 2 PIERDE!', True, (180, 0, 0))

speed_x = 3
speed_y = 3


while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if finish != True:
        window.fill(back)
        racket1.update_l()
        racket2.update_r()
        ball.rect.x += speed_x
        ball.rect.y += speed_y


        if sprite.collide_rect(racket1, ball) or sprite.collide_rect(racket2, ball):
            speed_x *= -1
            speed_y *= 1

        # SI LA PELOTA ALCANZA LOS BORDES DE LA PANTALLA, CANBIAR LA DIRECCION  DEL MOVIMIENTO
        if ball.rect.y > win_height-50 or ball.rect.y < 0:
            speed_y *= -1

        #SI LA PELOTA VA MAS ALLA DE LA PELOTA, MOSTRAR LA CONDICION DE DERROTA PARA
        if ball.rect.x < 0:
            finish = True
            window.blit(lose1, (200, 200))
            game_over = True


        #SI LA PELOTA VA MAS ALLA DE LA PELOTA, MOSTAR LA CONDICCION DE DERROTA
        if ball.rect.x < win_width:
            window.blit(lose2, (200, 200))
            game_over = True


       racket1.reset()
       racket2.reset()
       ball.reset()


    display.update()
    clock.tick(FPS)