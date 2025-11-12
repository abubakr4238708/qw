import pygame
import sys
import random

pygame.init()
pygame.mixer.init()

ШИРИНА = 800
ВЫСОТА = 600
экран = pygame.display.set_mode((ШИРИНА, ВЫСОТА))
pygame.display.set_caption("Уворачивайся от метеоритов")

# --- Фон ---
ФОН = pygame.image.load("d47ce5e4-aea2-469c-b284-6f736053d9d2.png").convert()
ФОН = pygame.transform.scale(ФОН, (ШИРИНА, ВЫСОТА))

# --- Цвета ---
БЕЛЫЙ = (255, 255, 255)
КРАСНЫЙ = (255, 50, 50)

# --- Шрифт ---
шрифт = pygame.font.SysFont("Arial", 32)

# --- Игрок ---
игрок = pygame.image.load("pngegg.png").convert_alpha()
игрок = pygame.transform.scale(игрок, (80, 80))
игрок_x = ШИРИНА // 2 - 40
игрок_y = ВЫСОТА - 100
скорость_игрока = 10

# --- Метеориты ---
метеорит = pygame.image.load("873461b5-7d75-47b6-91f3-9cefe2f86085.png").convert_alpha()
метеорит = pygame.transform.scale(метеорит, (60, 60))
метеориты = []
скорость_падения = 10
таймер_спавна = pygame.time.get_ticks()
интервал_спавна = 450
метеорит2 = pygame.image.load("873461b5-7d75-47b6-91f3-9cefe2f86085.png").convert_alpha()
метеорит2 = pygame.transform.scale(метеорит, (120, 120))
метеориты2 = []
скорость_падения2 = 7
таймер_спавна2 = pygame.time.get_ticks()
интервал_спавна2 = 450
# --- Пули ---
пули = []
скорость_пули = 12
# --- Звуки и музыка ---
pygame.mixer.music.load("background (2).mp3")
pygame.mixer.music.play(-1)
звук_поймал = pygame.mixer.Sound("pickup.mp3")
звук_промах = pygame.mixer.Sound("hit.mp3")
# --- Очки и жизни ---
очки = 0
жизни = 5
часы = pygame.time.Clock()
работает = True
# --- Функция создания метеорита ---
def создать_метеорит():
    x = random.randint(0, ШИРИНА - 60)
    rect = pygame.Rect(x, -60, 60, 60)
    метеориты.append(rect)
# --- Главный цикл игры ---
while работает:
    экран.blit(ФОН, (0, 0))
    текущее_время = pygame.time.get_ticks()

    # --- События ---
    for событие in pygame.event.get():
        if событие.type == pygame.QUIT:
            работает = False
        if событие.type == pygame.KEYDOWN:
            if событие.key == pygame.K_UP:  # выстрел
                пули.append(pygame.Rect(игрок_x + 35, игрок_y, 10, 20))

    # --- Управление игроком ---
    клавиши = pygame.key.get_pressed()
    if клавиши[pygame.K_LEFT] and игрок_x > 0:
        игрок_x -= скорость_игрока
    if клавиши[pygame.K_RIGHT] and игрок_x < ШИРИНА - 80:
        игрок_x += скорость_игрока

    # --- Спавн метеоритов ---
    if текущее_время - таймер_спавна > интервал_спавна:
        создать_метеорит()
        таймер_спавна = текущее_время

    # --- Обновление метеоритов ---
    for метеор in метеориты[:]:
        метеор.y += скорость_падения
        if метеор.y > ВЫСОТА:
            метеориты.remove(метеор)
            очки += 1
            звук_промах.play()


        # --- Проверка столкновения с игроком ---
        игрок_rect = pygame.Rect(игрок_x, игрок_y, 65, 65)
        if метеор.colliderect(игрок_rect):
            жизни -= 1
            звук_поймал.play()
            метеориты.remove(метеор)
            if жизни <= 0:
                работает = False

    # --- Обновление пуль ---
    for пуля in пули[:]:
        пуля.y -= скорость_пули
        if пуля.y < -20:
            пули.remove(пуля)
        else:
            # --- Проверка попадания в метеорит ---
            for метеор in метеориты[:]:
                if пуля.colliderect(метеор):
                    метеориты.remove(метеор)
                    if пуля in пули:
                        пули.remove(пуля)
                    очки += 3
                    звук_промах.play()
                    break

    # --- Отрисовка ---
    экран.blit(игрок, (игрок_x, игрок_y))
    for метеор in метеориты:
        экран.blit(метеорит, (метеор.x, метеор.y))
    for пуля in пули:
        pygame.draw.rect(экран, (255, 255, 0), пуля)

    # --- Текст ---
    текст = шрифт.render(f"Очки: {очки}", True, БЕЛЫЙ)
    hp_text = шрифт.render(f"Жизни: {жизни}", True, КРАСНЫЙ)
    экран.blit(текст, (10, 10))
    экран.blit(hp_text, (10, 50))

    pygame.display.flip()
    часы.tick(60)

pygame.quit()
sys.exit()


