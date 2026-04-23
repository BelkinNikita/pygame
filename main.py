import pygame
import sys
from typing import Tuple

# initialize pygame
pygame.init()

# ---------------- BASIC WINDOW ----------------
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pygame Demo")

clock = pygame.time.Clock()

# ---------------- COLORS ----------------
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED   = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE  = (0, 0, 255)

# ---------------- PLAYER ----------------
player_pos = [100, 100]
player_size = 50
speed = 5

# ---------------- DRAW FUNCTIONS ----------------
def draw_player(surface, pos: Tuple[int, int]):
    pygame.draw.rect(surface, BLUE, (*pos, player_size, player_size))

def draw_circle(surface):
    pygame.draw.circle(surface, RED, (400, 300), 40)

# ---------------- TEXT ----------------
font = pygame.font.SysFont("Arial", 24)

def draw_text(surface, text, pos):
    txt = font.render(text, True, BLACK)
    surface.blit(txt, pos)

# ---------------- MAIN LOOP ----------------
running = True
while running:
    screen.fill(WHITE)

    # -------- EVENTS --------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # -------- INPUT --------
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        player_pos[1] -= speed
    if keys[pygame.K_s]:
        player_pos[1] += speed
    if keys[pygame.K_a]:
        player_pos[0] -= speed
    if keys[pygame.K_d]:
        player_pos[0] += speed

    # -------- DRAW --------
    draw_player(screen, player_pos)
    draw_circle(screen)
    draw_text(screen, "Use WASD to move", (10, 10))

    # -------- UPDATE --------
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()

# ---------------- MOUSE INPUT ----------------

pos = pygame.mouse.get_pos()
click = pygame.mouse.get_pressed()
print(pos, click)


# ---------------- IMAGE LOADING ----------------

image = pygame.image.load("player.png")
image = pygame.transform.scale(image, (50, 50))
screen.blit(image, (100, 100))

# ---------------- COLLISION ----------------

rect1 = pygame.Rect(100, 100, 50, 50)
rect2 = pygame.Rect(120, 120, 50, 50)

if rect1.colliderect(rect2):
    print("Collision!")


# ---------------- SOUND ----------------
pygame.mixer.init()
sound = pygame.mixer.Sound("sound.wav")
sound.play()

# ---------------- BASIC CLASS ----------------
class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 50, 50)
        self.speed = 5

    def move(self, keys):
        if keys[pygame.K_w]:
            self.rect.y -= self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, BLUE, self.rect)


# ---------------- SIMPLE GAME LOOP TEMPLATE ----------------

while True:
    handle_events()
    update_game()
    draw_game()
