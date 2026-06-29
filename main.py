from pygame import *
from random import randint , uniform

init()


#===CLASES===

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, size_x, size_y, player_speed):
        sprite.Sprite.__init__(self)
        self.image = transform.scale(image.load(player_image), (size_x, size_y))
        self.speed = player_speed
        self.speed_base = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def draw(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        x_min = self.rect.x > 5
        x_max = self.rect.x < (window_w - 69)

        if keys[K_LEFT] and x_min:
            self.rect.x -= self.speed
        if keys[K_RIGHT] and x_max:
            self.rect.x += self.speed        

    def fire(self):
        bullet = Bullet(image_bullet, self.rect.centerx, self.rect.top, 15, 20, -15)
        bullets.add(bullet)

class Enemy(GameSprite):
    def create(self):
        self.rect.x = randint(0 , window_w)
        self.speed =  uniform(0.5 , self.speed_base)

    def update(self):
        global ship_lifes
        self.rect.y += self.speed
        if self.rect.y >= window_h:
            self.rect.y = -64
            self.rect.x = randint(0 , window_w - 64)
            self.speed =  uniform(0.5 , self.speed_base)
            ship_lifes -= 1
            
class Bullet(GameSprite):
    def update(self):
        global enemies
        self.rect.y += self.speed
        if self.rect.y < 0:
            self.kill()
        for enemy in enemies[:]:
            if enemy.rect.colliderect(self.rect):
                self.kill()
                enemies.remove(enemy)
                break



#---MUSICA---

mixer.init()

mixer.music.set_volume(0.3)
mixer.music.load('space.ogg')
mixer.music.play()
fire_sound = mixer.Sound('shot.ogg')


font.init()
font_text = font.Font(None, 80)

#---IMAGENES---

image_back = 'galaxy.jpg'
image_hero = 'rocket.png'
image_enemy = 'ufo.png'
image_victory = 'victory.png'
image_defeat = 'defeat.png'
image_bullet = 'bullet.png'

#---PANTALLA

window_w = 700
window_h = 500

window = display.set_mode((window_w , window_h))

clock = time.Clock()

background = transform.scale(image.load(image_back), (window_w, window_h))
background_victory = transform.scale(image.load(image_victory), (window_w , window_h))
background_defeat = transform.scale(image.load(image_defeat), (window_w , window_h ))

ship = Player(image_hero , 350 , 404 , 64 , 64 , 5)

ship_lifes = 3

enemies = [
    Enemy(image_enemy , 0 , -96 , 64 , 48 , 4),
    Enemy(image_enemy , 0 , -96 , 64 , 48 , 4),
    Enemy(image_enemy , 0 , -96 , 64 , 48 , 4),
    Enemy(image_enemy , 0 , -96 , 64 , 48 , 4)
]

bullets = sprite.Group()

for enemy in enemies:
    enemy.create()

#===CICLO PRINCIPAL===

game = True
game_state = 'game'
while game:
    for e in event.get():
        if e.type == QUIT:
            game = False
        
        elif e.type == KEYDOWN:
           if e.key == K_SPACE and game_state == 'game':
               fire_sound.play()
               ship.fire()

            

    window.blit(background,(0,0))


    if game_state == 'game':
        ship.update()
        ship.draw()
        
        for enemy in enemies:
            enemy.update()
            enemy.draw()
            if enemy.rect.colliderect(ship.rect):
                mixer.music.stop()
                game_state = 'lose'
                break
        
        bullets.update()
        bullets.draw(window)

        life_text = font_text.render('Life: ' + str(ship_lifes), True, (255, 255, 255)) 
        window.blit(life_text , (0 , 0))

        if ship_lifes <= 0:
            mixer.music.stop()
            game_state = 'lose'

        if len(enemies) <= 0:
            mixer.music.stop()
            game_state = 'win'

    elif game_state == 'lose':
        window.blit(background_defeat, (window_w // 2 - background_defeat.get_width() // 2, window_h // 2 - background_defeat.get_height() // 2))
    elif game_state == 'win':
        window.blit(background_victory, (window_w // 2 - background_victory.get_width() // 2, window_h // 2 - background_victory.get_height() // 2))


    clock.tick(60)
    display.update()


