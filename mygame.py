
import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("공 튕기기 게임")

clock = pygame.time.Clock()

# 공의 위치
x = 400
y = 300

# 공의 이동 방향
dx = 5
dy = 5

# 공의 반지름
radius = 20

running = True

while running:

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

    # 공 이동
    x += dx
    y += dy

    # 좌우 벽 충돌
    if x - radius <= 0 or x + radius >= 800:
        dx = -dx

    # 위아래 벽 충돌
    if y - radius <= 0 or y + radius >= 600:
        dy = -dy

    # 화면 그리기
    screen.fill((255, 255, 255))

    pygame.draw.circle(
        screen,
        (255, 0, 0),
        (x, y),
        radius
    )

    pygame.display.update()

    clock.tick(60)

pygame.quit()
