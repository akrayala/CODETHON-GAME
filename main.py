import pygame, random, sys

W, H = 800, 600
PEACE_T, ESCAPE_T = 8, 30 
pygame.init()
screen = pygame.display.set_mode((W, H))
clock = pygame.time.Clock()
fnt, big_fnt = pygame.font.SysFont("Verdana", 28), pygame.font.SysFont("Verdana", 60, bold=True)

def draw_car(x, y):
    pygame.draw.rect(screen, (34, 139, 34), (x, y, 50, 80), border_radius=8)
    pygame.draw.rect(screen, (135, 206, 250), (x+6, y+15, 38, 20))

def reset():
    return W//2-25, H-120, 0, pygame.time.get_ticks(), [], "START", -200, True

px, py, dist, start_t, debris, state, plane_y, ramp_open = reset()

while True:
    elapsed = (pygame.time.get_ticks() - start_t) / 1000
    screen.fill((20, 20, 25) if state != "PEACE" else (50, 60, 80))
    for e in pygame.event.get():
        if e.type == pygame.QUIT: pygame.quit(); sys.exit()
        if e.type == pygame.KEYDOWN:
            if state == "START": state, start_t = "PEACE", pygame.time.get_ticks()
            if state in ["WIN", "DEAD"] and e.key == pygame.K_r: px, py, dist, start_t, debris, state, plane_y, ramp_open = reset()

    if state in ["PEACE", "ESCAPE"]:
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and px > 110: px -= 8
        if keys[pygame.K_RIGHT] and px < 640: px += 8
        spd = 18 if keys[pygame.K_UP] else 7
        dist += spd
        
        if state == "PEACE" and elapsed > PEACE_T: 
            state, start_t = "ESCAPE", pygame.time.get_ticks()
        
        if state == "ESCAPE":
            if random.random() < 0.05: 
                sz = random.randint(20, 45)
                debris.append({'r': pygame.Rect(random.randint(110, 640), -50, sz, sz), 's': random.randint(6, 10)})
            for d in debris[:]:
                d['r'].y += d['s']
                if d['r'].colliderect(pygame.Rect(px, py, 50, 80)): state = "DEAD"
                if d['r'].y > H: debris.remove(d)
            if elapsed > ESCAPE_T: state = "LOADING" # 

    pygame.draw.rect(screen, (35, 35, 40), (100, 0, 600, H))
    pygame.draw.rect(screen, (255, 215, 0), (90, 0, 10, H)); pygame.draw.rect(screen, (255, 215, 0), (700, 0, 10, H))
    for i in range(0, H, 120):
        pygame.draw.rect(screen, (255, 255, 255), (W//2-150, (i + dist)%H, 8, 40))
        pygame.draw.rect(screen, (255, 255, 255), (W//2+140, (i + dist)%H, 8, 40))
    for d in debris: pygame.draw.rect(screen, (150, 70, 60), d['r'])
    
    if state in ["LOADING", "TAKEOFF", "WIN"]:
        pygame.draw.rect(screen, (170, 170, 180), (W//2-180, plane_y, 360, 420), border_radius=25)
        if ramp_open: pygame.draw.rect(screen, (70, 70, 75), (W//2-70, plane_y+380, 140, 100))
        if state == "LOADING":
            if plane_y < 30: plane_y += 5
            else:
                py -= 6
                if py < plane_y + 220: ramp_open, state = False, "TAKEOFF"
        elif state == "TAKEOFF":
            plane_y -= 12; py -= 12
            if plane_y < -500: state = "WIN"

    if state not in ["TAKEOFF", "WIN", "START"]: draw_car(px, py)


    if state == "START":
        screen.blit(big_fnt.render("MIDNIGHT ESCAPE", True, (255, 215, 0)), (130, H//3))
        screen.blit(fnt.render("PRESS ANY KEY TO START", True, (255, 255, 255)), (220, H//2))
    elif state == "PEACE":
        timer = big_fnt.render(str(int(PEACE_T - elapsed)), True, (255, 255, 255))
        screen.blit(timer, (W//2 - timer.get_width()//2, 50))
        screen.blit(fnt.render("UNTIL COLLAPSE", True, (200, 200, 200)), (W//2-100, 120))
    elif state == "ESCAPE":
        e_timer = fnt.render(f"EVACUATE! {max(0, int(ESCAPE_T - elapsed))}s", True, (255, 50, 50))
        screen.blit(e_timer, (25, 25))
    elif state == "WIN":
        screen.blit(big_fnt.render("ESCAPED!", True, (0, 255, 0)), (260, H//3))
        screen.blit(fnt.render("PRESS 'R' TO RESTART", True, (255, 255, 255)), (250, H//2))
    elif state == "DEAD":
        screen.blit(big_fnt.render("GAME OVER", True, (255, 0, 0)), (220, H//3))
        screen.blit(fnt.render("PRESS 'R' TO RETRY", True, (255, 255, 255)), (270, H//2))

    pygame.display.flip()
    clock.tick(60)