import pygame as pg
import math
import random


pg.init()
screen = pg.display.set_mode((800, 600))
pg.display.set_caption("Пинг-понг")

import pygame as pg

pg.init()
screen = pg.display.set_mode((800, 600))
font = pg.font.SysFont("Arial", 24)
mod = "menu"
red_gols = 0
blue_gols = 0
hit_sound = pg.mixer.Sound("hit.mp3")
goal_sound = pg.mixer.Sound("goal.mp3")

class Button:

    def __init__(self, x, y, width, height, color, text, target_mod):
        self.rect = pg.Rect(x, y, width, height)
        self.color = color
        self.text = text
        self.target_mod = target_mod
        self.text_surf = font.render(text, True, (255, 255, 255))
        self.text_rect = self.text_surf.get_rect(center=self.rect.center)
        pg.draw.rect(screen, self.color, self.rect)
        screen.blit(self.text_surf, self.text_rect)

    def check_click(self, mouse_pos):
        global mod
        if self.rect.collidepoint(mouse_pos):
            mod = self.target_mod

    def draw(self, surface):
        pg.draw.rect(surface, self.color, self.rect)
        surface.blit(self.text_surf, self.text_rect)
class Player(pg.sprite.Sprite):
    def __init__(self,player):
        self.player = player
        pg.sprite.Sprite.__init__(self)
        if self.player == "right":
            self.x = float(800)
            self.y = float(300)
        else:
            self.x = float(0)
            self.y = float(300)
        self.image = pg.Surface((25, 100))
        if self.player == "right":
            self.image.fill((255, 0, 0))
        if self.player == "left":
            self.image.fill((0, 0, 255))
        self.rect = self.image.get_rect(center=(self.x, self.y))

    def draw(self, surface):
        surface.blit(self.image, self.rect)
    def move(self):
        clock = pg.time.Clock()
        keys = pg.key.get_pressed()
        if self.player == "left":
            if keys[pg.K_w]:
                self.rect.y -= 10
            if keys[pg.K_s]:
                self.rect.y += 10
        if self.player == "right":
            if keys[pg.K_UP]:
                self.rect.y -= 10
            if keys[pg.K_DOWN]:
                self.rect.y += 10
        clock.tick(60)
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > 600:
            self.rect.bottom = 600
        print(self.y)

class Boll(pg.sprite.Sprite):
    def __init__(self):
        pg.sprite.Sprite.__init__(self)
        self.x = 400
        self.y = 300
        self.image = pg.Surface((20, 20), pg.SRCALPHA)
        pg.draw.circle(self.image, (200, 200, 200), (10, 10), 10)
        self.rect = self.image.get_rect(center=(self.x, self.y))
        self.angle = random.choice([45, 0, 180, 225])
        self.speed = 15

    def draw(self, surface):
        surface.blit(self.image, self.rect)
    def move(self):
        global red_gols
        global blue_gols
        radians = math.radians(self.angle)
        dx = math.cos(radians) * self.speed
        dy = math.sin(radians) * self.speed
        self.x += dx
        self.y += dy
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)
        if self.x <= 0:
            self.x = 400
            self.y = 300
            self.angle = random.choice([45, 0])
            self.speed = 0
            goal_sound.play()
            pg.time.delay(500)
            self.speed = 10
            red_gols += 1
        if self.x >= 800:
            self.x = 400
            self.y = 300
            self.angle = random.choice([180, 225])
            self.speed = 0
            goal_sound.play()
            pg.time.delay(500)
            self.speed = 10
            blue_gols += 1

class Bot(pg.sprite.Sprite):
    def __init__(self, side):
        self.player = side
        pg.sprite.Sprite.__init__(self)

        if self.player == "right":
            self.x, self.y = 800.0, 300.0
        else:
            self.x, self.y = 0.0, 300.0

        self.image = pg.Surface((25, 100))
        self.image.fill((0, 0, 255)) if self.player == "left" else self.image.fill((255, 0, 0))
        self.rect = self.image.get_rect(center=(int(self.x), int(self.y)))

        self.speed = 3
        self.error_chance = 40

    def draw(self, surface):
        surface.blit(self.image, self.rect)

    def move(self, boll):
        target_y = boll.rect.centery + random.randint(-self.error_chance, self.error_chance)

        if self.rect.centery < target_y:
            self.rect.y += self.speed
        elif self.rect.centery > target_y:
            self.rect.y -= self.speed

        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > 600:
            self.rect.bottom = 600
player1 = Player("right")
player2 = Player("left")
boll = Boll()
bot = Bot("left")
btn1 = Button(100, 100, 250, 50, (200, 0, 0), "Против бота", "diff_select")
btn2 = Button(100, 200, 250, 50, (0, 150, 0), "Против игрока", "game")
btn_easy = Button(275, 150, 250, 50, (0, 200, 0), "Легко", "game_bot_easily")
btn_norm = Button(275, 250, 250, 50, (200, 200, 0), "Нормально", "game_bot_normal")
btn_hard = Button(275, 350, 250, 50, (200, 0, 0), "Сложно", "game_bot_hard")
btn_back = Button(350, 550, 100, 50, (0, 150, 0), "в меню", "menu")
round_started = False
start_ticks = 0
running = True
while running:
    screen.fill((20, 20, 20))
    mouse_pos = pg.mouse.get_pos()

    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False

        if event.type == pg.MOUSEBUTTONDOWN:
            btn1.check_click(mouse_pos)
            btn2.check_click(mouse_pos)
            btn_back.check_click(mouse_pos)
    if mod == "menu":
        btn1.draw(screen)
        btn2.draw(screen)
        player1 = Player("right")
        player2 = Player("left")
        boll = Boll()
        red_gols = 0
        blue_gols = 0
        round_started = False
    if mod == "diff_select":
        screen.fill((30, 30, 30))
        title = font.render("Выберите сложность:", True, (255, 255, 255))
        screen.blit(title, (290, 80))
        btn_easy.draw(screen)
        btn_norm.draw(screen)
        btn_hard.draw(screen)
        btn_back.draw(screen)
        if event.type == pg.MOUSEBUTTONDOWN:
            btn_easy.check_click(mouse_pos)
            btn_norm.check_click(mouse_pos)
            btn_hard.check_click(mouse_pos)
            btn_hard.check_click(mouse_pos)
            btn_back.check_click(mouse_pos)
    def handle_bot_game():
        global round_started, mod
        if not round_started:
            screen.fill((0, 0, 0))
            game_start_text_bot = font.render(f"Раунд Начинается:", True, (255, 255, 0))
            screen.blit(game_start_text_bot, (300, 130))
            pg.display.flip()
            pg.time.delay(2000)
            round_started = True
        goal_text1_bot = font.render(f"{red_gols}", True, (255, 255, 0))
        goal_text2_bot = font.render(f"{blue_gols}", True, (255, 255, 0))
        game_over_text_player = font.render(f"Раунд Закончен Победил Игрок", True, (255, 255, 0))
        game_over_text_bot = font.render(f"Раунд Закончен Победил Бот", True, (255, 255, 0))
        game_over_text_player_unstoppable = font.render(f"Получено достижение The impossible is possible", True, (255, 255, 0))
        screen.blit(goal_text2_bot, (370, 10))
        screen.blit(goal_text1_bot, (430, 10))
        player1.move()
        player1.draw(screen)
        boll.draw(screen)
        boll.move()
        bot.move(boll)
        bot.draw(screen)
        btn_back.draw(screen)
        pg.draw.line(screen, (255, 255, 255), (400, 0), (400, 550), 2)
        if boll.rect.colliderect(player1.rect):
            boll.angle = 180 - boll.angle
            hit_sound.play()

        if boll.rect.colliderect(bot.rect):
            boll.angle = 180 - boll.angle
            hit_sound.play()

        if boll.y <= 0 or boll.y >= 580:
            boll.angle = -boll.angle
            hit_sound.play()

        if boll.rect.colliderect(player1.rect):
            if boll.rect.centery < player1.rect.top + 40:
                boll.angle = 45 + boll.angle
                hit_sound.play()
            elif boll.rect.centery >  player1.rect.bottom - 40:
                boll.angle = 45 - boll.angle
                hit_sound.play()

        if boll.rect.colliderect(bot.rect):
            if boll.rect.centery < bot.rect.top + 40:
                boll.angle = 45 + boll.angle
                hit_sound.play()
            elif boll.rect.centery >  bot.rect.bottom - 40:
                boll.angle = 45 - boll.angle
                hit_sound.play()

        if boll.rect.colliderect(player1.rect):
            if boll.rect.centery < player1.rect.top + 30:
                boll.angle = 30 + boll.angle
                hit_sound.play()
            elif boll.rect.centery >  player1.rect.bottom - 30:
                boll.angle = 30 - boll.angle
                hit_sound.play()

        if boll.rect.colliderect(bot.rect):
            if boll.rect.centery < bot.rect.top + 30:
                boll.angle = 30 + boll.angle
                hit_sound.play()
            elif boll.rect.centery >  bot.rect.bottom - 30:
                boll.angle = 30 - boll.angle
                hit_sound.play()


        if red_gols >= 11 and mod == "game_bot_hard" and blue_gols == 0:
            screen.blit(game_over_text_player, (300, 300))
            screen.blit(game_over_text_player_unstoppable, (325, 325))
            screen.blit(goal_text2_bot, (370, 10))
            screen.blit(goal_text1_bot, (430, 10))
            pg.display.flip()
            pg.time.delay(2000)
            mod = "menu"

        if red_gols >= 11:
            screen.blit(game_over_text_player, (300, 300))
            screen.blit(goal_text2_bot, (370, 10))
            screen.blit(goal_text1_bot, (430, 10))
            pg.display.flip()
            pg.time.delay(2000)
            mod = "menu"

        elif blue_gols >= 11:
            screen.blit(game_over_text_bot, (340, 300))
            screen.blit(goal_text2_bot, (370, 10))
            screen.blit(goal_text1_bot, (430, 10))
            pg.display.flip()
            pg.time.delay(2000)
            mod = "menu"




    if mod == "game_bot_easily":
        bot.speed = 5
        bot.error_chance = 120
        boll.speed = 7
        handle_bot_game()

    if mod == "game_bot_normal":
        bot.speed = 6
        bot.error_chance = 100
        boll.speed = 7
        handle_bot_game()

    if mod == "game_bot_hard":
        bot.speed = 7
        bot.error_chance = 80
        boll.speed = 8
        handle_bot_game()


    if mod == "game":
        if not round_started:
            screen.fill((0, 0, 0))
            game_start_text = font.render(f"Раунд Начинается:", True, (255, 255, 0))
            screen.blit(game_start_text, (300, 130))
            pg.display.flip()
            pg.time.delay(2000)
            round_started = True
        boll.speed = 15
        goal_text1 = font.render(f"{red_gols}", True, (255, 255, 0))
        goal_text2 = font.render(f"{blue_gols}", True, (255, 255, 0))
        blue_win = font.render("Победил синий", True, (255, 255, 0))
        red_win = font.render("Победил Красный", True, (255, 255, 0))
        screen.blit(goal_text2, (370, 10))
        screen.blit(goal_text1, (430, 10))
        player1.move()
        player1.draw(screen)
        player2.move()
        player2.draw(screen)
        btn_back.draw(screen)
        boll.draw(screen)
        boll.move()
        pg.draw.line(screen, (255,255,255), (400, 0), (400, 550), 2)
        if boll.rect.colliderect(player1.rect):
            boll.angle = 180 - boll.angle
            hit_sound.play()

        if boll.rect.colliderect(player2.rect):
            boll.angle = 180 - boll.angle
            hit_sound.play()

        if boll.y <= 0 or boll.y >= 580:
            boll.angle = -boll.angle
            hit_sound.play()


        if boll.rect.colliderect(player1.rect):
            if boll.rect.centery < player1.rect.top + 40:
                boll.angle = 45 + boll.angle
                hit_sound.play()
            elif boll.rect.centery >  player1.rect.bottom - 40:
                boll.angle = 45 - boll.angle
                hit_sound.play()

        if boll.rect.colliderect(bot.rect):
            if boll.rect.centery < bot.rect.top + 40:
                boll.angle = 45 + boll.angle
                hit_sound.play()
            elif boll.rect.centery >  bot.rect.bottom - 40:
                boll.angle = 45 - boll.angle
                hit_sound.play()

        if boll.rect.colliderect(player1.rect):
            if boll.rect.centery < player1.rect.top + 30:
                boll.angle = 30 + boll.angle
                hit_sound.play()
            elif boll.rect.centery >  player1.rect.bottom - 30:
                boll.angle = 30 - boll.angle
                hit_sound.play()

        if boll.rect.colliderect(bot.rect):
            if boll.rect.centery < bot.rect.top + 30:
                boll.angle = 30 + boll.angle
                hit_sound.play()
            elif boll.rect.centery >  bot.rect.bottom - 30:
                boll.angle = 30 - boll.angle
                hit_sound.play()

        if red_gols >= 11:
            screen.blit(red_win, (340, 300))
            pg.display.flip()
            pg.time.delay(2000)
            mod = "menu"


        elif blue_gols >= 11:
            screen.blit(blue_win, (340, 300))
            pg.display.flip()
            pg.time.delay(2000)
            mod = "menu"






    pg.display.flip()


pg.quit()

running = True
if event.type == pg.MOUSEBUTTONDOWN:
    if mod == "menu":
        btn1.check_click(mouse_pos)
        btn2.check_click(mouse_pos)
    elif mod == "diff_select":
        btn_easy.check_click(mouse_pos)
        if btn_easy.rect.collidepoint(mouse_pos):
            bot.speed, bot.error_chance = 3, 70
        btn_norm.check_click(mouse_pos)
        if btn_norm.rect.collidepoint(mouse_pos):
            bot.speed, bot.error_chance = 5, 40
        btn_hard.check_click(mouse_pos)
        if btn_hard.rect.collidepoint(mouse_pos):
            bot.speed, bot.error_chance = 9, 10
    btn_back.check_click(mouse_pos)


    screen.fill((30, 30, 30))


    pg.display.flip()


pg.quit()
