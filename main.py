import pygame
import os

pygame.init()
pygame.mixer.init()

WIDTH, HEIGHT = 900, 500
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space War")

ASSETS = os.path.join(os.path.dirname(__file__), 'Assets')

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
DARK_GRAY = (40, 40, 40)
GRAY = (200, 200, 200)

BORDER = pygame.Rect(WIDTH//2 - 5, 0, 10, HEIGHT)

BULLET_HIT_SOUND = pygame.mixer.Sound(os.path.join(ASSETS, 'hit.mp3'))
BULLET_FIRE_SOUND = pygame.mixer.Sound(os.path.join(ASSETS, 'zap.mp3'))
BULLET_HIT_SOUND.set_volume(0.4)
BULLET_FIRE_SOUND.set_volume(0.4)

HEALTH_FONT = pygame.font.SysFont('comicsans', 40)
WINNER_FONT = pygame.font.SysFont('comicsans', 100)
TITLE_FONT = pygame.font.SysFont('comicsans', 80)
SUBTITLE_FONT = pygame.font.SysFont('comicsans', 30)
SCORE_FONT = pygame.font.SysFont('comicsans', 32)
MENU_FONT = pygame.font.SysFont('comicsans', 40)


FPS = 60
VEL =  6
BULLET_VEL = 10
MAX_BULLETS = 3
SPACESHIP_WIDTH, SPACESHIP_HEIGHT = 55, 40

YELLOW_HIT = pygame.USEREVENT + 1
RED_HIT = pygame.USEREVENT + 2

YELLOW_SPACESHIP_IMAGE = pygame.image.load(
    os.path.join(ASSETS, 'spaceship_yellow.png'))
YELLOW_SPACESHIP = pygame.transform.rotate(pygame.transform.scale(
    YELLOW_SPACESHIP_IMAGE, (SPACESHIP_WIDTH, SPACESHIP_HEIGHT)), 90)

RED_SPACESHIP_IMAGE = pygame.image.load(
    os.path.join(ASSETS, 'spaceship_red.png'))
RED_SPACESHIP = pygame.transform.rotate(pygame.transform.scale(
    RED_SPACESHIP_IMAGE, (SPACESHIP_WIDTH, SPACESHIP_HEIGHT)), 270)

SPACE = pygame.transform.scale(pygame.image.load(
    os.path.join(ASSETS, 'space.png')), (WIDTH, HEIGHT))


def draw_window(red, yellow, red_bullets, yellow_bullets, red_health, yellow_health, red_score, yellow_score):
    WIN.blit(SPACE, (0, 0))
    pygame.draw.rect(WIN, BLACK, BORDER)

    red_health_text = HEALTH_FONT.render(
        "Health: " + str(red_health), 1, WHITE)
    yellow_health_text = HEALTH_FONT.render(
        "Health: " + str(yellow_health), 1, WHITE)
    WIN.blit(red_health_text, (WIDTH - red_health_text.get_width() - 10, 10))
    WIN.blit(yellow_health_text, (10, 10))


    score_text = SCORE_FONT.render(f"Yellow {yellow_score}  -  {red_score} Red", 1, WHITE)
    score_x = WIDTH//2 - score_text.get_width()//2
    score_bg = pygame.Rect(score_x - 12, 46, score_text.get_width() + 24, 36)
    pygame.draw.rect(WIN, DARK_GRAY, score_bg, border_radius=8)
    pygame.draw.rect(WIN, GRAY, score_bg, 2, border_radius=8)

    score_y = score_bg.y + (score_bg.height - score_text.get_height()) // 2
    WIN.blit(score_text, (score_x, score_y))

    mini_yellow = pygame.transform.scale(YELLOW_SPACESHIP, (24, 16))
    mini_red = pygame.transform.scale(RED_SPACESHIP, (24, 16))
    WIN.blit(mini_yellow, (score_x - 28, score_y))
    WIN.blit(mini_red, (score_x + score_text.get_width() + 4, score_y))

    WIN.blit(YELLOW_SPACESHIP, (yellow.x, yellow.y))
    WIN.blit(RED_SPACESHIP, (red.x, red.y))

    for bullet in red_bullets:
        pygame.draw.rect(WIN, RED, bullet)

    for bullet in yellow_bullets:
        pygame.draw.rect(WIN, YELLOW, bullet)

    pygame.display.update()

def draw_home_screen():

    WIN.blit(SPACE, (0, 0))
    
    
    for i in range(50):
        pygame.draw.circle(WIN, WHITE, (i * 18, (pygame.time.get_ticks() // 20 + i * 13) % HEIGHT), 1)
    
    
    title_text = TITLE_FONT.render("SPACE WAR", 1, YELLOW)
    title_shadow = TITLE_FONT.render("SPACE WAR", 1, BLACK)
    WIN.blit(title_shadow, (WIDTH//2 - title_text.get_width()//2 + 3, HEIGHT//2 - 120 + 3))
    WIN.blit(title_text, (WIDTH//2 - title_text.get_width()//2, HEIGHT//2 - 120))
    
    
    subtitle_text = SUBTITLE_FONT.render("Two Players Battle in Space!", 1, WHITE)
    WIN.blit(subtitle_text, (WIDTH//2 - subtitle_text.get_width()//2, HEIGHT//2 - 35))
    
   
    WIN.blit(YELLOW_SPACESHIP, (WIDTH//2 - 100, HEIGHT//2 + 20))
    WIN.blit(RED_SPACESHIP, (WIDTH//2 + 50, HEIGHT//2 + 20))
    
   
    vs_text = MENU_FONT.render("VS", 1, RED)
    WIN.blit(vs_text, (WIDTH//2 - vs_text.get_width()//2, HEIGHT//2 + 30))
    
    
    if pygame.time.get_ticks() // 500 % 2 == 0:
        start_text = MENU_FONT.render("Press SPACE or ENTER to Start", 1, YELLOW)
        WIN.blit(start_text, (WIDTH//2 - start_text.get_width()//2, HEIGHT//2 + 120))
    
    
    controls_yellow = SUBTITLE_FONT.render("Yellow: W A S D | Left CTRL to Shoot", 1, GRAY)
    controls_red = SUBTITLE_FONT.render("Red:   Arrow Keys | Right CTRL to Shoot", 1, GRAY)
    WIN.blit(controls_yellow, (WIDTH//2 - controls_yellow.get_width()//2, HEIGHT - 80))
    WIN.blit(controls_red, (WIDTH//2 - controls_red.get_width()//2, HEIGHT - 45))
    
    pygame.display.update()


def draw_pause_menu():
    menu_box = pygame.Rect(WIDTH//2 - 250, HEIGHT//2 - 150, 500, 300)
    pygame.draw.rect(WIN, DARK_GRAY, menu_box)
    pygame.draw.rect(WIN, WHITE, menu_box, 3)

    title_text = TITLE_FONT.render("PAUSED", 1, YELLOW)
    resume_text = MENU_FONT.render("Press P to Resume", 1, WHITE)
    quit_text = MENU_FONT.render("Press Q to Quit", 1, RED)

    WIN.blit(title_text, (WIDTH//2 - title_text.get_width()//2, HEIGHT//2 - 100))
    WIN.blit(resume_text, (WIDTH//2 - resume_text.get_width()//2, HEIGHT//2 - 20))
    WIN.blit(quit_text, (WIDTH//2 - quit_text.get_width()//2, HEIGHT//2 + 40))

    pygame.display.update()


def yellow_handle_movement(keys_pressed, yellow):
    if keys_pressed[pygame.K_a] and yellow.x - VEL > 0:  # LEFT
        yellow.x -= VEL
    if keys_pressed[pygame.K_d] and yellow.x + VEL + yellow.width < BORDER.x:  # RIGHT
        yellow.x += VEL
    if keys_pressed[pygame.K_w] and yellow.y - VEL > 0:  # UP
        yellow.y -= VEL
    if keys_pressed[pygame.K_s] and yellow.y + VEL + yellow.height < HEIGHT - 15:  # DOWN
        yellow.y += VEL


def red_handle_movement(keys_pressed, red):
    if keys_pressed[pygame.K_LEFT] and red.x - VEL > BORDER.x + BORDER.width:  # LEFT
        red.x -= VEL
    if keys_pressed[pygame.K_RIGHT] and red.x + VEL + red.width < WIDTH:  # RIGHT
        red.x += VEL
    if keys_pressed[pygame.K_UP] and red.y - VEL > 0:  # UP
        red.y -= VEL
    if keys_pressed[pygame.K_DOWN] and red.y + VEL + red.height < HEIGHT - 15:  # DOWN
        red.y += VEL


def handle_bullets(yellow_bullets, red_bullets, yellow, red):
    for bullet in yellow_bullets:
        bullet.x += BULLET_VEL
        if red.colliderect(bullet):
            pygame.event.post(pygame.event.Event(RED_HIT))
            yellow_bullets.remove(bullet)
        elif bullet.x > WIDTH:
            yellow_bullets.remove(bullet)

    for bullet in red_bullets:
        bullet.x -= BULLET_VEL
        if yellow.colliderect(bullet):
            pygame.event.post(pygame.event.Event(YELLOW_HIT))
            red_bullets.remove(bullet)
        elif bullet.x < 0:
            red_bullets.remove(bullet)


def draw_winner(text):
    draw_text = WINNER_FONT.render(text, 1, WHITE)
    WIN.blit(draw_text, (WIDTH/2 - draw_text.get_width() /
                         2, HEIGHT/2 - draw_text.get_height()/2))
    pygame.display.update()
    pygame.time.delay(3000)


def main():
    clock = pygame.time.Clock()
    run = True
    started = False
    paused = False
    red_score = 0
    yellow_score = 0

    while run:
        red = pygame.Rect(700, 300, SPACESHIP_WIDTH, SPACESHIP_HEIGHT)
        yellow = pygame.Rect(100, 300, SPACESHIP_WIDTH, SPACESHIP_HEIGHT)
        red_bullets = []
        yellow_bullets = []
        red_health = 10
        yellow_health = 10

        while run:
            clock.tick(FPS)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                    break

                if event.type == pygame.KEYDOWN:
                    if not started:
                        if event.key in (pygame.K_SPACE, pygame.K_RETURN):
                            started = True
                        elif event.key == pygame.K_q:
                            run = False
                        continue

                    if event.key == pygame.K_p:
                        paused = not paused  # Toggle pause

                    if not paused:
                        if event.key == pygame.K_LCTRL and len(yellow_bullets) < MAX_BULLETS:
                            bullet = pygame.Rect(
                                yellow.x + yellow.width, yellow.y + yellow.height//2 - 2, 10, 5)
                            yellow_bullets.append(bullet)
                            BULLET_FIRE_SOUND.play()

                        if event.key == pygame.K_RCTRL and len(red_bullets) < MAX_BULLETS:
                            bullet = pygame.Rect(
                                red.x, red.y + red.height//2 - 2, 10, 5)
                            red_bullets.append(bullet)
                            BULLET_FIRE_SOUND.play()
                    else:
                        if event.key == pygame.K_q:
                            run = False
                            break

                if started and not paused:
                    if event.type == RED_HIT:
                        red_health -= 1
                        BULLET_HIT_SOUND.play()

                    if event.type == YELLOW_HIT:
                        yellow_health -= 1
                        BULLET_HIT_SOUND.play()

            if not run:
                break

            if not started:
                draw_home_screen()
                continue

            if paused:
                draw_pause_menu()
                continue

            winner_text = ""
            if red_health <= 0:
                winner_text = "Yellow Wins!"

            if yellow_health <= 0:
                winner_text = "Red Wins!"

            if winner_text != "":
                if red_health <= 0:
                    yellow_score += 1
                if yellow_health <= 0:
                    red_score += 1

                draw_winner(winner_text)
                started = False
                paused = False
                break

            keys_pressed = pygame.key.get_pressed()
            yellow_handle_movement(keys_pressed, yellow)
            red_handle_movement(keys_pressed, red)

            handle_bullets(yellow_bullets, red_bullets, yellow, red)

            draw_window(red, yellow, red_bullets, yellow_bullets,
                        red_health, yellow_health, red_score, yellow_score)

        if not run:
            break

    pygame.quit()


if __name__ == "__main__":
    main()
