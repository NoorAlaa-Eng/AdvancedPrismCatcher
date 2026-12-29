import pygame
import random
import math
from array import array

pygame.mixer.pre_init(22050, -16, 1)  
pygame.init()

# ---------------- Window settings ----------------
WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Prism Catcher")
clock = pygame.time.Clock()

# ---------------- Colors ----------------
WHITE = (255, 255, 255)
BLACK = (15, 15, 20)
GOLD = (255, 210, 60)
GRAY = (90, 70, 110)
LIGHT = (210, 200, 240)
RED = (255, 70, 80)
GREEN = (60, 220, 120)
BLUE = (70, 140, 255)
HEART = (255, 80, 110)

PADDLE_COLORS = [RED, GREEN, BLUE]
COLOR_NAMES = ["RED", "GREEN", "BLUE"]

# ---------------- Game variables (shared by everyone) ----------------
state = "MENU"          
score = 0
high_score = 0
lives = 3
caught = 0             
missed = 0            
wrong = 0             

paddle_x = WIDTH // 2  
paddle_y = 555
paddle_w = 130
paddle_h = 20
paddle_speed = 8
color_index = 2        
flash_timer = 0      

orbs = []             
rings = []           
popups = []           
fall_speed = 3
spawn_timer = 0
ORB_RADIUS = 16

def make_beep(frequency, duration_ms, volume=0.4):
    try:
        rate = 22050
        n = int(rate * duration_ms / 1000)
        samples = array("h", [0] * n)
        for i in range(n):
            fade = 1 - i / n                      
            samples[i] = int(32767 * volume * fade * math.sin(2 * math.pi * frequency * i / rate))
        return pygame.mixer.Sound(buffer=samples.tobytes())
    except Exception:
        return None

def play(sound):
    if sound is not None:
        sound.play()

sound_catch = make_beep(880, 120)    
sound_wrong = make_beep(180, 250)     
sound_bomb = make_beep(70, 600, 0.6) 


# Mohamed's Part ( 42410359 )

def draw_background():
    top = (25, 15, 70)
    bottom = (110, 40, 140)
    for y in range(HEIGHT):
        t = y / HEIGHT
        r = int(top[0] + (bottom[0] - top[0]) * t)
        g = int(top[1] + (bottom[1] - top[1]) * t)
        b = int(top[2] + (bottom[2] - top[2]) * t)
        pygame.draw.line(screen, (r, g, b), (0, y), (WIDTH, y))


def draw_paddle():
    rect = pygame.Rect(0, 0, paddle_w, paddle_h)
    rect.center = (paddle_x, paddle_y)
    if flash_timer > 0:
        color = WHITE
    else:
        color = PADDLE_COLORS[color_index]
    pygame.draw.rect(screen, color, rect, border_radius=10)
    pygame.draw.rect(screen, WHITE, rect, 3, border_radius=10)


def draw_orbs():
    for orb in orbs:
        x, y, color = int(orb[0]), int(orb[1]), orb[2]
        if color == "BOMB":
            pygame.draw.circle(screen, BLACK, (x, y), ORB_RADIUS + 1)
            pygame.draw.circle(screen, RED, (x, y), ORB_RADIUS + 1, 2)
            pygame.draw.line(screen, LIGHT, (x + 8, y - 14), (x + 14, y - 24), 3)
            pygame.draw.circle(screen, (255, 160, 0), (x + 15, y - 26), 4)
        else:
            pygame.draw.circle(screen, color, (x, y), ORB_RADIUS)
            pygame.draw.circle(screen, WHITE, (x, y), ORB_RADIUS, 2)
            pygame.draw.circle(screen, WHITE, (x - 5, y - 5), 4)   


def move_orbs():
    for orb in orbs:
        orb[1] += fall_speed


def update_effects():
    global flash_timer
    for ring in rings[:]:
        ring[2] += 2                
        if ring[2] > 50:
            rings.remove(ring)
    for p in popups[:]:
        p[1] -= 1                    
        p[4] -= 1                    
        if p[4] <= 0:
            popups.remove(p)
    if flash_timer > 0:
        flash_timer -= 1


def draw_effects():
    for ring in rings:
        pygame.draw.circle(screen, ring[3], (ring[0], ring[1]), ring[2], 4)
    for p in popups:
        draw_text(p[2], 26, p[3], p[0], p[1])


# Noor's Part ( 42410282 )

def move_paddle(dx): #change in x
    global paddle_x #global 3ashna h t change it kteer
    paddle_x += dx
    half = paddle_w // 2
    if paddle_x < half: # less than half so the paddle is on the left 
        paddle_x = half # back to the normal
    if paddle_x > WIDTH - half: # bigger than half so the paddle is on the right 
        paddle_x = WIDTH - half # puts back to origian, 

def handle_input():
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        move_paddle(-paddle_speed)
    if keys[pygame.K_RIGHT]:
        move_paddle(paddle_speed)

def next_color():
    global color_index
    color_index += 1          #next color
    if color_index > 2:       #after blue
        color_index = 0       #back to red

def spawn_orb():
    global spawn_timer
    spawn_timer -= 1                          # take 1 away every frame
    if spawn_timer <= 0:                      # time for a new orb
        x = random.randint(16, 784)           # random place, left to right
        if random.randint(1, 8) == 1:         # 1 in 8 chance
            color = "BOMB"
        else:                                 # the other 7 numbers
            color = random.choice(PADDLE_COLORS)   # random red, green or blue
        orbs.append([x, -16, color])          # add it just above the screen
        spawn_timer = random.randint(25, 50)  # wait 25 to 50 frames


def check_collisions():
    global lives, missed, wrong

    paddle_rect = pygame.Rect(0, 0, paddle_w, paddle_h)
    paddle_rect.center = (paddle_x, paddle_y)

    for orb in orbs[:]:
        x, y, color = orb                      

        orb_rect = pygame.Rect(0, 0, 32, 32)   
        orb_rect.center = (x, y)

        if paddle_rect.colliderect(orb_rect):  
            orbs.remove(orb)

            if color == "BOMB":                        
                game_over()
                return
            elif color == PADDLE_COLORS[color_index]:   
                play(sound_catch)
                add_score(10)
            else:                                       
                play(sound_wrong)
                lives -= 1
                wrong += 1

        elif y > 616:                          
            orbs.remove(orb)
            if color != "BOMB":
                missed += 1

    if lives <= 0:                             
        game_over()

# Ahmed's Part ( 42410469 )

fonts = {}   


def get_font(size):
    if size not in fonts:
        fonts[size] = pygame.font.SysFont("arial", size, bold=True)
    return fonts[size]


def draw_text(text, size, color, x, y):
    font = get_font(size)
    image = font.render(text, True, color)
    rect = image.get_rect(center=(x, y))
    screen.blit(image, rect)


def draw_heart(x, y, color):
    pygame.draw.circle(screen, color, (x - 6, y), 9)
    pygame.draw.circle(screen, color, (x + 6, y), 9)
    pygame.draw.polygon(screen, color, [(x - 15, y + 3), (x + 15, y + 3), (x, y + 19)])


def draw_hud():
    draw_text("SCORE  " + str(score), 26, WHITE, 100, 30)
    draw_text(COLOR_NAMES[color_index], 30, PADDLE_COLORS[color_index], WIDTH // 2, 30)
    draw_text("SPACE = change color", 14, LIGHT, WIDTH // 2, 58)
    for i in range(3):
        if i < lives:
            draw_heart(WIDTH - 120 + i * 35, 28, HEART)
        else:
            draw_heart(WIDTH - 120 + i * 35, 28, GRAY)


def add_score(points):
    global score, caught, fall_speed
    score += points
    caught += 1
    fall_speed = 3 + (score // 50) * 0.5
    if fall_speed > 10:          # do not get too fast
        fall_speed = 10


def draw_menu():
    title = "PRISM CATCHER"
    rainbow = [RED, (255, 160, 60), GOLD, GREEN, (60, 220, 220), BLUE, (170, 100, 255)]
    font = get_font(64)
    x = WIDTH // 2 - font.size(title)[0] // 2
    for i in range(len(title)):
        letter = font.render(title[i], True, rainbow[i % len(rainbow)])
        screen.blit(letter, (x, 120))
        x += letter.get_width()

    draw_text("Catch the orbs that match your color!", 22, WHITE, WIDTH // 2, 225)
    # "Press ENTER" blinks (shown half of every second)
    if pygame.time.get_ticks() % 1000 < 600:
        draw_text("Press ENTER to start", 30, GOLD, WIDTH // 2, 285)
    draw_text("LEFT / RIGHT  move      SPACE  change color      P  pause", 16, LIGHT, WIDTH // 2, 575)


def draw_pause():
    dark = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    dark.fill((0, 0, 0, 150))                     # see-through black layer
    screen.blit(dark, (0, 0))
    draw_text("PAUSED", 70, WHITE, WIDTH // 2, 260)
    draw_text("Press P to continue", 24, LIGHT, WIDTH // 2, 330)


def draw_game_over():
    draw_text("GAME OVER", 64, RED, WIDTH // 2, 85)

    box = pygame.Rect(180, 170, 440, 300)
    dark = pygame.Surface((box.width, box.height), pygame.SRCALPHA)
    dark.fill((0, 0, 0, 120))
    screen.blit(dark, box.topleft)
    pygame.draw.rect(screen, WHITE, box, 2, border_radius=14)
    draw_text("SCORE REPORT", 28, GOLD, WIDTH // 2, 200)

    total = caught + missed + wrong
    if total > 0:
        accuracy = int(caught / total * 100)
    else:
        accuracy = 0

    report = [
        ("Final score", str(score), WHITE),
        ("High score", str(high_score), GOLD),
        ("Orbs caught", str(caught), GREEN),
        ("Orbs missed", str(missed), (255, 160, 60)),
        ("Wrong catches", str(wrong), RED),
        ("Accuracy", str(accuracy) + " %", BLUE),
    ]
    font = get_font(22)
    y = 235
    for name, value, color in report:
        screen.blit(font.render(name, True, LIGHT), (210, y))
        value_img = font.render(value, True, color)
        screen.blit(value_img, (590 - value_img.get_width(), y))
        y += 38

    draw_text("R  play again        M  main menu", 22, WHITE, WIDTH // 2, 520)


def game_over():
    global state, high_score
    play(sound_bomb)
    if score > high_score:
        high_score = score
    state = "GAME_OVER"


def reset_game():
    global score, lives, caught, missed, wrong, paddle_x, color_index
    global flash_timer, fall_speed, spawn_timer
    score = 0
    lives = 3
    caught = 0
    missed = 0
    wrong = 0
    paddle_x = WIDTH // 2
    color_index = 2
    flash_timer = 0
    fall_speed = 3
    spawn_timer = 0
    orbs.clear()
    rings.clear()
    popups.clear()


def handle_events():
    global state
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.KEYDOWN:
            if state == "MENU":
                if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                    reset_game()
                    state = "PLAYING"
            elif state == "PLAYING":
                if event.key == pygame.K_SPACE:
                    next_color()
                elif event.key == pygame.K_p:
                    state = "PAUSED"
            elif state == "PAUSED":
                if event.key == pygame.K_p:
                    state = "PLAYING"
            elif state == "GAME_OVER":
                if event.key == pygame.K_r or event.key == pygame.K_RETURN:
                    reset_game()
                    state = "PLAYING"
                elif event.key == pygame.K_m or event.key == pygame.K_ESCAPE:
                    state = "MENU"
    return True


def update():
    if state == "PLAYING":
        handle_input()
        spawn_orb()
        move_orbs()
        update_effects()
        check_collisions()


def draw():
    draw_background()
    if state == "MENU":
        draw_menu()
    elif state == "GAME_OVER":
        draw_game_over()
    else:  # PLAYING or PAUSED
        draw_orbs()
        draw_effects()
        draw_paddle()
        draw_hud()
        if state == "PAUSED":
            draw_pause()
    pygame.display.flip()


def main():
    running = True
    while running:
        running = handle_events()   
        update()                  
        draw()                     
        clock.tick(60)              
    pygame.quit()


if __name__ == "__main__":
    main()