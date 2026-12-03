import pygame

pygame.init()
screen = pygame.display.set_mode((600, 800))
clock = pygame.time.Clock()

player_img = pygame.image.load("player.png")
enemy_img = pygame.image.load("enemy.png")
player_bullet_img = pygame.image.load("bullet.png")
enemy_bullet_img = pygame.image.load("enemy_bullet.png")
play_img = pygame.image.load("play.png")
exit_img = pygame.image.load("exit.png")

play_btn = play_img.get_rect()
play_btn.x = 200
play_btn.y = 320

exit_btn = exit_img.get_rect()
exit_btn.x = 200
exit_btn.y = 410

player = player_img.get_rect()
player.x = 275
player.y = 700
player_hp = 3

enemy1 = enemy_img.get_rect()
enemy1.x = 90
enemy1.y = 60
enemy1_hp = 5
enemy1_alive = True

enemy2 = enemy_img.get_rect()
enemy2.x = 270
enemy2.y = 60
enemy2_hp = 5
enemy2_alive = True

enemy3 = enemy_img.get_rect()
enemy3.x = 450
enemy3.y = 60
enemy3_hp = 5
enemy3_alive = True

shoot_timer1 = 0
shoot_timer2 = 20
shoot_timer3 = 40

respawn_timer1 = 0
respawn_timer2 = 0
respawn_timer3 = 0

player_bullets = []
enemy_bullets = []

running = True
in_menu = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if in_menu:
            if event.type == pygame.MOUSEBUTTONDOWN:
                if play_btn.collidepoint(event.pos):
                    in_menu = False
                if exit_btn.collidepoint(event.pos):
                    running = False
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_UP:
                new_bullet = player_bullet_img.get_rect()
                new_bullet.centerx = player.centerx
                new_bullet.bottom = player.top
                player_bullets.append(new_bullet)

    if in_menu:
        screen.fill((15, 15, 25))
        screen.blit(play_img, play_btn)
        screen.blit(exit_img, exit_btn)
        pygame.display.flip()
        clock.tick(60)
        continue
    # УПРАВЛЕНИЕ ИГРОКОМ
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= 6
    if keys[pygame.K_RIGHT]:
        player.x += 6

    # ВРАГ
    if enemy1_alive:
        shoot_timer1 += 1
        if shoot_timer1 >= 72:
            shoot_timer1 = 0
            new_bullet = enemy_bullet_img.get_rect()
            new_bullet.centerx = enemy1.centerx
            new_bullet.top = enemy1.bottom
            enemy_bullets.append(new_bullet)
    else:
        respawn_timer1 += 1
        if respawn_timer1 >= 180:
            respawn_timer1 = 0
            enemy1_alive = True
            enemy1_hp = 5

    if enemy2_alive:
        shoot_timer2 += 1
        if shoot_timer2 >= 72:
            shoot_timer2 = 0
            new_bullet = enemy_bullet_img.get_rect()
            new_bullet.centerx = enemy2.centerx
            new_bullet.top = enemy2.bottom
            enemy_bullets.append(new_bullet)
    else:
        respawn_timer2 += 1
        if respawn_timer2 >= 180:
            respawn_timer2 = 0
            enemy2_alive = True
            enemy2_hp = 5

    if enemy3_alive:
        shoot_timer3 += 1
        if shoot_timer3 >= 72:
            shoot_timer3 = 0
            new_bullet = enemy_bullet_img.get_rect()
            new_bullet.centerx = enemy3.centerx
            new_bullet.top = enemy3.bottom
            enemy_bullets.append(new_bullet)
    else:
        respawn_timer3 += 1
        if respawn_timer3 >= 180:
            respawn_timer3 = 0
            enemy3_alive = True
            enemy3_hp = 5

    # ПУЛИ ИГРОКА
    for bullet in player_bullets[:]:
        bullet.y -= 9

        if bullet.bottom < 0:
            player_bullets.remove(bullet)
        elif enemy1_alive and bullet.colliderect(enemy1):
            player_bullets.remove(bullet)
            enemy1_hp -= 1
            if enemy1_hp <= 0:
                enemy1_alive = False
        elif enemy2_alive and bullet.colliderect(enemy2):
            player_bullets.remove(bullet)
            enemy2_hp -= 1
            if enemy2_hp <= 0:
                enemy2_alive = False
        elif enemy3_alive and bullet.colliderect(enemy3):
            player_bullets.remove(bullet)
            enemy3_hp -= 1
            if enemy3_hp <= 0:
                enemy3_alive = False

    # ПУЛИ ВРАГОВ
    for bullet in enemy_bullets[:]:
        bullet.y += 6

        if bullet.top > 800:
            enemy_bullets.remove(bullet)
        elif bullet.colliderect(player):
            enemy_bullets.remove(bullet)
            player_hp -= 1
            if player_hp <= 0:
                running = False

    # ОТРИСОВКА
    screen.fill((15, 15, 25))
    screen.blit(player_img, player)

    if enemy1_alive:
        screen.blit(enemy_img, enemy1)
    if enemy2_alive:
        screen.blit(enemy_img, enemy2)
    if enemy3_alive:
        screen.blit(enemy_img, enemy3)

    for bullet in player_bullets:
        screen.blit(player_bullet_img, bullet)
    for bullet in enemy_bullets:
        screen.blit(enemy_bullet_img, bullet)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
