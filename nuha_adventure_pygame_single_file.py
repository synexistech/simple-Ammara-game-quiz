# Nuha Adventure — a single-file Pygame runner for kids 💖
# -------------------------------------------------------
# Features
# - Cute endless runner with jump/double-jump
# - Coins ⭐, Hearts ❤️ (extra life), Shield 🛡️ (temporary invulnerability)
# - Particle effects, parallax mountains, clouds, day–night cycle
# - Pause (ESC), Easy Mode (F1), Super Mode after 10 coins
# - Saves high score to "nuha_adventure_highscore.txt"
# No external images/sounds needed — everything is drawn with shapes.
# -------------------------------------------------------
# Controls
#   Space / Up Arrow / W  = Jump (double-jump in air)
#   ESC                   = Pause/Resume (in game)
#   Enter                 = Start from menu / play again on Game Over
#   R                     = Restart current run
#   Q                     = Quit game
#   Enter                 = Start from menu / play again on Game Over
# -------------------------------------------------------

import pygame as pg
import random, math, os

# --------------- Config ---------------
WIDTH, HEIGHT = 960, 540
GROUND_Y = HEIGHT - 96
TITLE = "Nuha Adventure"
PLAYER_NAME = "Nuha"
FPS = 60

# difficulty
BASE_SPEED = 6.0
EASY_SPEED = 4.0
OBSTACLE_BASE_COOLDOWN = 1.0   # seconds
COIN_CHANCE = 0.55
PWR_CHANCE = 0.20
SUPER_COINS_NEEDED = 10

# colors
WHITE = (245,245,245)
BLACK = (20,20,24)
GOLD  = (255,215,0)
SKY_DAY = (135, 206, 235)
SKY_NIGHT = (8, 20, 32)
GRASS = (60, 160, 80)

pg.mixer.pre_init(44100, -16, 1)  # Mono mixer
pg.init()
pg.mixer.init()  # Initialize sound mixer
screen = pg.display.set_mode((WIDTH, HEIGHT))
pg.display.set_caption(TITLE)
clock = pg.time.Clock()
font = pg.font.SysFont("Arial", 24)
font_big = pg.font.SysFont("Arial", 48, bold=True)

# --------------- Sounds (using pygame.mixer for simple beeps) ---------------
def play_jump():
    try:
        pg.mixer.Sound(pg.mixer.Sound(buffer=pg.sndarray.make_sound(pg.sndarray.array([4000]*1000, dtype=pg.sndarray.Sint16)))).play()
    except:
        pass  # Fallback if sound fails

def play_coin():
    try:
        pg.mixer.Sound(pg.mixer.Sound(buffer=pg.sndarray.make_sound(pg.sndarray.array([8000]*500, dtype=pg.sndarray.Sint16)))).play()
    except:
        pass

def play_hit():
    try:
        pg.mixer.Sound(pg.mixer.Sound(buffer=pg.sndarray.make_sound(pg.sndarray.array([200]*2000, dtype=pg.sndarray.Sint16)))).play()
    except:
        pass

def play_correct():
    try:
        pg.mixer.Sound(pg.mixer.Sound(buffer=pg.sndarray.make_sound(pg.sndarray.array([6000]*1000, dtype=pg.sndarray.Sint16)))).play()
    except:
        pass

def play_wrong():
    try:
        pg.mixer.Sound(pg.mixer.Sound(buffer=pg.sndarray.make_sound(pg.sndarray.array([300]*2000, dtype=pg.sndarray.Sint16)))).play()
    except:
        pass

# --------------- Quiz System ---------------
class Quiz:
    def __init__(self):
        self.active = False
        self.question = ""
        self.options = []
        self.correct_answer = ""
        self.quiz_type = ""

    def start_quiz(self):
        quiz_types = ['math', 'spelling', 'alif_ba_ta', 'quran']
        self.quiz_type = random.choice(quiz_types)
        if self.quiz_type == 'math':
            self.generate_math_quiz()
        elif self.quiz_type == 'spelling':
            self.generate_spelling_quiz()
        elif self.quiz_type == 'alif_ba_ta':
            self.generate_alif_ba_ta_quiz()
        elif self.quiz_type == 'quran':
            self.generate_quran_quiz()
        self.active = True

    def generate_math_quiz(self):
        operations = ['+', '-', '*']
        op = random.choice(operations)
        if op == '+':
            a = random.randint(1, 20)
            b = random.randint(1, 20)
            self.question = f"What is {a} + {b}?"
            self.correct_answer = str(a + b)
        elif op == '-':
            a = random.randint(10, 30)
            b = random.randint(1, a)
            self.question = f"What is {a} - {b}?"
            self.correct_answer = str(a - b)
        else:
            a = random.randint(1, 10)
            b = random.randint(1, 10)
            self.question = f"What is {a} × {b}?"
            self.correct_answer = str(a * b)
        wrongs = []
        while len(wrongs) < 3:
            wrong = str(int(self.correct_answer) + random.randint(-5, 5))
            if wrong != self.correct_answer and wrong not in wrongs and int(wrong) >= 0:
                wrongs.append(wrong)
        self.options = [self.correct_answer] + wrongs
        random.shuffle(self.options)

    def generate_spelling_quiz(self):
        words = ['cat', 'dog', 'run', 'jump', 'play', 'sun', 'moon', 'star', 'tree', 'house']
        word = random.choice(words)
        self.question = f"How do you spell '{word}'?"
        self.correct_answer = word
        wrongs = []
        while len(wrongs) < 3:
            wrong = ''.join(random.sample(word, len(word)))
            if wrong != word and wrong not in wrongs:
                wrongs.append(wrong)
        self.options = [self.correct_answer] + wrongs
        random.shuffle(self.options)

    def generate_shapes_quiz(self):
        shapes = ['circle', 'square', 'triangle', 'rectangle', 'star', 'heart']
        shape = random.choice(shapes)
        self.question = f"What shape is this? (Imagine a {shape})"
        self.correct_answer = shape
        wrongs = []
        all_shapes = shapes.copy()
        while len(wrongs) < 3:
            wrong = random.choice(all_shapes)
            if wrong != shape and wrong not in wrongs:
                wrongs.append(wrong)
        self.options = [self.correct_answer] + wrongs
        random.shuffle(self.options)

    def generate_colors_quiz(self):
        colors = ['red', 'blue', 'green', 'yellow', 'orange', 'purple', 'pink', 'black', 'white']
        color = random.choice(colors)
        self.question = f"What color is this? (Imagine {color})"
        self.correct_answer = color
        wrongs = []
        all_colors = colors.copy()
        while len(wrongs) < 3:
            wrong = random.choice(all_colors)
            if wrong != color and wrong not in wrongs:
                wrongs.append(wrong)
        self.options = [self.correct_answer] + wrongs
        random.shuffle(self.options)

    def generate_numbers_quiz(self):
        numbers = ['one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten']
        number_word = random.choice(numbers)
        number_map = {'one': '1', 'two': '2', 'three': '3', 'four': '4', 'five': '5',
                     'six': '6', 'seven': '7', 'eight': '8', 'nine': '9', 'ten': '10'}
        self.question = f"What number is '{number_word}'?"
        self.correct_answer = number_map[number_word]
        wrongs = []
        all_numbers = list(number_map.values())
        while len(wrongs) < 3:
            wrong = random.choice(all_numbers)
            if wrong != self.correct_answer and wrong not in wrongs:
                wrongs.append(wrong)
        self.options = [self.correct_answer] + wrongs
        random.shuffle(self.options)

    def generate_fruits_quiz(self):
        fruits = ['apple', 'banana', 'orange', 'grape', 'strawberry', 'watermelon', 'pineapple', 'cherry']
        fruit = random.choice(fruits)
        self.question = f"What fruit is this? (Imagine a {fruit})"
        self.correct_answer = fruit
        wrongs = []
        all_fruits = fruits.copy()
        while len(wrongs) < 3:
            wrong = random.choice(all_fruits)
            if wrong != fruit and wrong not in wrongs:
                wrongs.append(wrong)
        self.options = [self.correct_answer] + wrongs
        random.shuffle(self.options)

    def generate_alif_ba_ta_quiz(self):
        letters = ['alif', 'ba', 'ta', 'tha', 'jeem', 'ha', 'kha', 'dal', 'thal', 'ra', 'zay', 'seen', 'sheen', 'sad', 'dad', 'ta', 'tha', 'ayn', 'ghayn', 'fa', 'qaf', 'kaf', 'lam', 'meem', 'noon', 'ha', 'waw', 'ya']
        letter = random.choice(letters)
        self.question = f"What is the Arabic letter '{letter}'?"
        self.correct_answer = letter
        wrongs = []
        all_letters = letters.copy()
        while len(wrongs) < 3:
            wrong = random.choice(all_letters)
            if wrong != letter and wrong not in wrongs:
                wrongs.append(wrong)
        self.options = [self.correct_answer] + wrongs
        random.shuffle(self.options)

    def generate_quran_quiz(self):
        verses = [
            ("Al-Fatiha", "Bismillahir Rahmanir Rahim"),
            ("Al-Baqarah", "Allahu la ilaha illa huwa alhayyu alqayyum"),
            ("Al-Imran", "Alif lam meem"),
            ("An-Nisa", "Ya ayyuha alnnasu ittaqu rabbakum"),
            ("Al-Ma'idah", "Ya ayyuha allatheena amanu awfoo bialAAuqoodi")
        ]
        surah, verse = random.choice(verses)
        self.question = f"Complete the verse from Surah {surah}: '{verse[:20]}...'"
        self.correct_answer = verse
        wrongs = []
        all_verses = [v for s, v in verses if v != verse]
        while len(wrongs) < 3 and all_verses:
            wrong = random.choice(all_verses)
            if wrong not in wrongs:
                wrongs.append(wrong)
        self.options = [self.correct_answer] + wrongs
        random.shuffle(self.options)

    def check_answer(self, answer):
        correct = answer == self.correct_answer
        self.active = False
        return correct

# --------------- Utilities ---------------

def lerp(a, b, t):
    return a + (b - a) * t

def lerp_color(c1, c2, t):
    return tuple(int(lerp(c1[i], c2[i], t)) for i in range(3))

def draw_star(surf, x, y, r, color):
    pts = []
    spikes = 5
    for i in range(spikes*2):
        ang = i * math.pi/spikes
        rad = r if i % 2 == 0 else r*0.45
        pts.append((x + math.cos(ang- math.pi/2)*rad, y + math.sin(ang- math.pi/2)*rad))
    pg.draw.polygon(surf, color, pts)

def draw_heart(surf, x, y, size, color):
    # two circles + triangle-ish polygon
    r = size//3
    pg.draw.circle(surf, color, (int(x-r), int(y-r)), r)
    pg.draw.circle(surf, color, (int(x+r), int(y-r)), r)
    pts = [(x-1.7*r, y-r), (x+1.7*r, y-r), (x, y+2*r)]
    pg.draw.polygon(surf, color, pts)

# --------------- Parallax background ---------------
class Parallax:
    def __init__(self):
        self.t = 0
        self.clouds = [
            [random.randint(0, WIDTH), random.randint(30, 180), random.randint(40, 90), random.uniform(0.3, 0.8)]
            for _ in range(10)
        ]
    def update(self, speed):
        self.t += 1/FPS
        for c in self.clouds:
            c[0] -= speed * 0.3 * c[3]
            if c[0] < -120:
                c[0] = WIDTH + random.randint(0, 200)
                c[1] = random.randint(30, 180)
                c[2] = random.randint(40, 90)
                c[3] = random.uniform(0.3, 0.8)
    def draw(self, surf):
        # day-night cycle
        cycle = (math.sin(pg.time.get_ticks()/10000.0) + 1)/2  # 0..1
        sky = lerp_color(SKY_NIGHT, SKY_DAY, cycle)
        surf.fill(sky)
        # sun/moon
        orb_y = lerp(120, 60, cycle)
        orb_x = lerp(120, WIDTH-120, cycle)
        pg.draw.circle(surf, (255, 240, 180), (int(orb_x), int(orb_y)), 28)
        # clouds
        for x, y, r, k in self.clouds:
            for i in range(3):
                pg.draw.circle(surf, (255,255,255), (int(x+i*r*0.6), int(y + (i%2)*6)), int(r*0.6))
        # mountains layers
        self.draw_mountains(surf, 0.25, (40,60,90))
        self.draw_mountains(surf, 0.5, (60,80,110))
    def draw_mountains(self, surf, parallax, color):
        base_y = HEIGHT-160
        pts = []
        for i in range(0, WIDTH+60, 30):
            h = 60 + 40*math.sin((i + pg.time.get_ticks()*0.02*parallax)/80.0)
            pts.append((i, base_y - h))
        pts = [(0, HEIGHT), (0, base_y)] + pts + [(WIDTH, base_y), (WIDTH, HEIGHT)]
        pg.draw.polygon(surf, color, pts)

# --------------- Ground stripe ---------------
class Ground:
    def __init__(self):
        self.offset = 0
    def update(self, speed):
        self.offset = (self.offset + speed) % 40
    def draw(self, surf):
        pg.draw.rect(surf, GRASS, (0, GROUND_Y, WIDTH, HEIGHT-GROUND_Y))
        # stripes
        for x in range(-40, WIDTH, 40):
            pg.draw.rect(surf, (46, 122, 62), (x-self.offset, GROUND_Y+28, 20, 8), border_radius=3)

# --------------- Player ---------------
class Player:
    def __init__(self):
        self.w, self.h = 44, 56
        self.x = 120
        self.y = GROUND_Y - self.h
        self.vy = 0
        self.on_ground = True
        self.double_ok = True
        self.lives = 3
        self.shield = 0.0
        self.super = 0.0
        self.particles = []
    @property
    def rect(self):
        return pg.Rect(int(self.x), int(self.y), self.w, self.h)
    def jump(self):
        if self.on_ground:
            self.vy = -12
            self.on_ground = False
            self.double_ok = True
            self.spawn_jump_particles()
        elif self.double_ok:
            self.vy = -11
            self.double_ok = False
            self.spawn_jump_particles()
    def hit(self):
        if self.shield > 0 or self.super > 0: return False
        self.lives -= 1
        return True
    def add_shield(self, secs=5):
        self.shield = max(self.shield, secs)
    def add_super(self, secs=6):
        self.super = max(self.super, secs)
    def update(self, dt):
        g = 24
        self.vy += g*dt
        self.y += self.vy
        if self.y >= GROUND_Y - self.h:
            self.y = GROUND_Y - self.h
            self.vy = 0
            self.on_ground = True
        if self.shield > 0: self.shield -= dt
        if self.super > 0: self.super -= dt
        # particles update
        for p in self.particles[:]:
            p['life'] -= dt
            if p['life'] <= 0:
                self.particles.remove(p)
                continue
            p['x'] += p['vx']*dt
            p['y'] += p['vy']*dt
            p['vy'] += 120*dt
    def spawn_jump_particles(self):
        for _ in range(14):
            self.particles.append({
                'x': self.x + self.w/2,
                'y': self.y + self.h,
                'vx': random.uniform(-120, 120),
                'vy': random.uniform(-260, -80),
                'life': random.uniform(0.3, 0.6)
            })
    def draw(self, surf):
        # body
        c = (250, 120, 180) if self.super > 0 else (120, 180, 250)
        pg.draw.rect(surf, c, self.rect, border_radius=12)
        # face
        eye_y = self.y + 18
        pg.draw.circle(surf, BLACK, (self.x+14, int(eye_y)), 4)
        pg.draw.circle(surf, BLACK, (self.x+self.w-14, int(eye_y)), 4)
        pg.draw.arc(surf, BLACK, (self.x+10, self.y+28, 24, 16), math.pi*0.1, math.pi-0.1, 2)
        # name plate
        label = font.render(PLAYER_NAME, True, WHITE)
        surf.blit(label, (self.x + self.w/2 - label.get_width()/2, self.y-24))
        # shield aura
        if self.shield > 0:
            pg.draw.ellipse(surf, (200,230,255), self.rect.inflate(16,16), 3)
        # particles
        for p in self.particles:
            pg.draw.circle(surf, GOLD, (int(p['x']), int(p['y'])), 3)

# --------------- Obstacles / Coins / Powerups ---------------
class Obstacle:
    def __init__(self, x, y, kind, speed):
        self.x = x
        self.y = y
        self.kind = kind  # 'rock', 'spike', 'bird'
        self.speed = speed
        if kind == 'rock':
            self.rect = pg.Rect(x, y-30, 40, 30)
        elif kind == 'spike':
            self.rect = pg.Rect(x, y-46, 34, 46)
        else:
            self.rect = pg.Rect(x, y-28, 46, 28)
    def update(self):
        self.x -= self.speed
        self.rect.x = int(self.x)
    def draw(self, surf):
        if self.kind == 'rock':
            pg.draw.rect(surf, (110,110,120), self.rect, border_radius=6)
            pg.draw.rect(surf, (90,90,100), self.rect.inflate(-14,-14), border_radius=4)
        elif self.kind == 'spike':
            pts = [(self.rect.centerx, self.rect.top), (self.rect.left, self.rect.bottom), (self.rect.right, self.rect.bottom)]
            pg.draw.polygon(surf, (160, 60, 60), pts)
        else:  # bird
            pg.draw.ellipse(surf, (70,70,90), self.rect)
            pg.draw.polygon(surf, (70,70,90), [
                (self.rect.left-8, self.rect.centery),
                (self.rect.left+12, self.rect.centery-10),
                (self.rect.left+12, self.rect.centery+10)])

class Coin:
    def __init__(self, x, y, speed):
        self.x, self.y = x, y
        self.r = 10
        self.speed = speed
        self.alive = True
    def update(self):
        self.x -= self.speed
    def draw(self, surf):
        draw_star(surf, int(self.x), int(self.y), self.r, GOLD)
    def rect(self):
        return pg.Rect(int(self.x-self.r), int(self.y-self.r), self.r*2, self.r*2)

class PowerUp:
    def __init__(self, x, y, speed, kind):
        self.x, self.y = x, y
        self.kind = kind  # 'shield' or 'heart'
        self.speed = speed
        self.alive = True
    def update(self):
        self.x -= self.speed
    def draw(self, surf):
        if self.kind == 'shield':
            pg.draw.circle(surf, (180,220,255), (int(self.x), int(self.y)), 14, 3)
            pg.draw.circle(surf, (180,220,255), (int(self.x), int(self.y)), 6)
        else:
            draw_heart(surf, int(self.x), int(self.y), 18, (220,80,80))
    def rect(self):
        return pg.Rect(int(self.x-14), int(self.y-14), 28, 28)

# --------------- Game State ---------------
class Game:
    def __init__(self):
        self.reset_all()
        self.easy = False
        self.load_highscore()
        self.quiz = Quiz()
        self.game_mode = 'menu'  # menu, quiz, play
    def load_highscore(self):
        self.highscore = 0
        try:
            if os.path.exists("nuha_adventure_highscore.txt"):
                with open("nuha_adventure_highscore.txt", "r") as f:
                    self.highscore = int(f.read().strip() or 0)
        except: pass
    def save_highscore(self):
        try:
            with open("nuha_adventure_highscore.txt", "w") as f:
                f.write(str(int(self.highscore)))
        except: pass
    def reset_all(self):
        self.player = Player()
        self.parallax = Parallax()
        self.ground = Ground()
        self.obstacles = []
        self.coins = []
        self.pwrs = []
        self.score = 0
        self.coin_count = 0
        self.time = 0
        self.spawn_timer = 0
        self.state = 'MENU'  # MENU, PLAY, PAUSE, OVER, QUIZ
        if hasattr(self, 'quiz'):
            self.quiz.active = False
    def current_speed(self):
        base = EASY_SPEED if self.easy else BASE_SPEED
        # small ramp with time; super mode speeds up
        ramp = min(5.0, self.time/12)
        spd = base + ramp
        if self.player.super > 0: spd *= 1.35
        return spd
    def update(self, dt):
        speed = self.current_speed()
        self.time += dt
        self.parallax.update(speed)
        self.ground.update(speed)
        self.player.update(dt)
        # spawn logic
        self.spawn_timer -= dt
        if self.spawn_timer <= 0:
            self.spawn_wave(speed)
            cd = max(0.55, OBSTACLE_BASE_COOLDOWN - min(0.5, self.time/35))
            self.spawn_timer = cd
        # move objects
        for arr in (self.obstacles, self.coins, self.pwrs):
            for o in arr:
                o.update()
        # cleanup
        self.obstacles = [o for o in self.obstacles if o.x > -100]
        self.coins = [c for c in self.coins if c.x > -50 and c.alive]
        self.pwrs = [p for p in self.pwrs if p.x > -50 and p.alive]
        # collisions
        self.handle_collisions()
        # score
        self.score += dt * 10 * (1.2 if self.player.super>0 else 1.0)
    def handle_collisions(self):
        pr = self.player.rect
        # obstacles
        for o in self.obstacles[:]:
            if pr.colliderect(o.rect):
                if self.player.super>0 or self.player.shield>0:
                    self.obstacles.remove(o)
                else:
                    play_hit()
                    if self.player.hit():
                        self.flash = 8
                    self.obstacles.remove(o)
        # coins
        for c in self.coins[:]:
            if pr.colliderect(c.rect()):
                play_coin()
                self.coin_count += 1
                self.score += 5
                c.alive = False
                self.coins.remove(c)
                if self.coin_count % SUPER_COINS_NEEDED == 0:
                    self.player.add_super(6)
        # powerups
        for p in self.pwrs[:]:
            if pr.colliderect(p.rect()):
                if p.kind == 'shield':
                    self.player.add_shield(6)
                else:
                    self.player.lives = min(5, self.player.lives+1)
                p.alive = False
                self.pwrs.remove(p)
    def spawn_wave(self, speed):
        x = WIDTH + 40
        r = random.random()
        if r < 0.5:
            kind = random.choice(['rock','spike'])
            self.obstacles.append(Obstacle(x, GROUND_Y, kind, speed))
        else:
            # flying bird at two heights
            y = random.choice([GROUND_Y-140, GROUND_Y-220])
            self.obstacles.append(Obstacle(x, y, 'bird', speed+1.2))
        # coins arc
        if random.random() < COIN_CHANCE:
            base_y = random.choice([GROUND_Y-120, GROUND_Y-200])
            for i in range(6):
                self.coins.append(Coin(x+ i*36, base_y - int(24*math.sin(i/5*math.pi)), speed))
        # power-up
        if random.random() < PWR_CHANCE:
            kind = random.choice(['shield','heart'])
            py = random.choice([GROUND_Y-130, GROUND_Y-210])
            self.pwrs.append(PowerUp(x+random.randint(80,160), py, speed, kind))
    def draw_hud(self, surf):
        # score
        txt = font.render(f"Score: {int(self.score)}", True, WHITE)
        surf.blit(txt, (16, 14))
        # coins
        draw_star(surf, 160, 24, 10, GOLD)
        ctxt = font.render(f"x {self.coin_count}", True, WHITE)
        surf.blit(ctxt, (176, 14))
        # lives
        for i in range(self.player.lives):
            draw_heart(surf, WIDTH-24 - i*22, 26, 14, (240,90,90))
        # super bar
        if self.player.super>0:
            w = int((self.player.super/6)*160)
            pg.draw.rect(surf, (255, 120, 220), (WIDTH//2-80, 16, w, 10), border_radius=5)
            pg.draw.rect(surf, WHITE, (WIDTH//2-80, 16, 160, 10), 2, border_radius=5)
    def draw(self):
        self.parallax.draw(screen)
        self.ground.draw(screen)
        # draw entities
        for c in self.coins: c.draw(screen)
        for p in self.pwrs: p.draw(screen)
        for o in self.obstacles: o.draw(screen)
        self.player.draw(screen)
        self.draw_hud(screen)
    # --------------- Screens ---------------
    def draw_menu(self):
        self.parallax.draw(screen)
        self.ground.draw(screen)
        title = font_big.render(TITLE, True, WHITE)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 120))
        sub = font.render("Press 1 for Quiz, Enter for Play", True, WHITE)
        screen.blit(sub, (WIDTH//2 - sub.get_width()//2, 200))
        hs = font.render(f"High Score: {int(self.highscore)}", True, WHITE)
        screen.blit(hs, (WIDTH//2 - hs.get_width()//2, 240))
        # mascot
        pg.draw.circle(screen, (255,240,200), (WIDTH//2, 360), 34)
        draw_heart(screen, WIDTH//2, 360, 20, (240,90,90))
    def draw_pause(self):
        shade = pg.Surface((WIDTH, HEIGHT), pg.SRCALPHA)
        shade.fill((0,0,0,140))
        screen.blit(shade, (0,0))
        t = font_big.render("Paused", True, WHITE)
        screen.blit(t, (WIDTH//2 - t.get_width()//2, HEIGHT//2-40))
        s = font.render("ESC to resume — R to restart", True, WHITE)
        screen.blit(s, (WIDTH//2 - s.get_width()//2, HEIGHT//2+8))
    def draw_over(self):
        self.parallax.draw(screen)
        self.ground.draw(screen)
        t = font_big.render("Game Over", True, WHITE)
        screen.blit(t, (WIDTH//2 - t.get_width()//2, 160))
        s = font.render(f"Score: {int(self.score)} | High: {int(self.highscore)}", True, WHITE)
        screen.blit(s, (WIDTH//2 - s.get_width()//2, 210))
        s2 = font.render("Press Enter to play again", True, WHITE)
        screen.blit(s2, (WIDTH//2 - s2.get_width()//2, 250))
        # Trigger quiz on death
        self.quiz.start_quiz()
        self.state = 'QUIZ'

    def draw_quiz(self):
        shade = pg.Surface((WIDTH, HEIGHT), pg.SRCALPHA)
        shade.fill((0,0,0,180))
        screen.blit(shade, (0,0))
        # quiz box
        box_w, box_h = 600, 300
        box_x = (WIDTH - box_w) // 2
        box_y = (HEIGHT - box_h) // 2
        pg.draw.rect(screen, WHITE, (box_x, box_y, box_w, box_h), border_radius=10)
        pg.draw.rect(screen, BLACK, (box_x, box_y, box_w, box_h), 3, border_radius=10)
        # question
        q_text = font.render(self.quiz.question, True, BLACK)
        screen.blit(q_text, (WIDTH//2 - q_text.get_width()//2, box_y + 30))
        # options
        options = self.quiz.options
        for i, opt in enumerate(options):
            opt_text = font.render(f"{i+1}. {opt}", True, BLACK)
            screen.blit(opt_text, (WIDTH//2 - opt_text.get_width()//2, box_y + 80 + i*40))
        # instructions
        inst = font.render("Press 1-4 to answer", True, BLACK)
        screen.blit(inst, (WIDTH//2 - inst.get_width()//2, box_y + box_h - 40))

# --------------- Main Loop ---------------

def main():
    game = Game()
    running = True
    dt = 1.0/FPS

    while running:
        for e in pg.event.get():
            if e.type == pg.QUIT:
                running = False
            elif e.type == pg.KEYDOWN:
                if e.key == pg.K_q:
                    running = False
                if game.state == 'MENU':
                    if e.key == pg.K_1:
                        game.quiz.start_quiz()
                        game.state = 'QUIZ'
                    elif e.key == pg.K_RETURN:
                        game.state = 'PLAY'
                elif game.state == 'PLAY':
                    if e.key in (pg.K_SPACE, pg.K_UP, pg.K_w):
                        play_jump()
                        game.player.jump()
                    elif e.key == pg.K_ESCAPE:
                        game.state = 'PAUSE'
                    elif e.key == pg.K_F1:
                        game.easy = not game.easy
                    elif e.key == pg.K_r:
                        game.reset_all(); game.state = 'PLAY'
                    elif e.key == pg.K_PAGEUP:
                        pass  # Ignore Page Up to prevent issues
                elif game.state == 'PAUSE':
                    if e.key == pg.K_ESCAPE:
                        game.state = 'PLAY'
                    elif e.key == pg.K_r:
                        game.reset_all(); game.state = 'PLAY'
                elif game.state == 'OVER':
                    if e.key == pg.K_RETURN:
                        game.reset_all(); game.state = 'PLAY'
                elif game.state == 'QUIZ':
                    if e.key in (pg.K_1, pg.K_2, pg.K_3, pg.K_4):
                        idx = e.key - pg.K_1
                        if idx < len(game.quiz.options):
                            answer = game.quiz.options[idx]
                            correct = game.quiz.check_answer(answer)
                            if correct:
                                play_correct()
                                game.player.lives = min(5, game.player.lives + 1)  # extra life for correct answer
                            else:
                                play_wrong()
                            game.state = 'PLAY' if game.game_mode == 'play' else 'MENU'

        if game.state == 'MENU':
            game.parallax.update(0.4)
            game.ground.update(0.4)
            game.draw_menu()
        elif game.state == 'PLAY':
            game.update(dt)
            if game.player.lives <= 0:
                game.state = 'OVER'
                if game.score > game.highscore:
                    game.highscore = int(game.score)
                    game.save_highscore()
            game.draw()
        elif game.state == 'PAUSE':
            game.draw()
            game.draw_pause()
        elif game.state == 'OVER':
            game.draw_over()
        elif game.state == 'QUIZ':
            game.draw_quiz()

        pg.display.flip()
        dt = clock.tick(FPS)/1000.0

    pg.quit()

if __name__ == '__main__':
    main()
