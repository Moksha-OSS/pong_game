import pygame

# 1. The Setup
pygame.init()
screen_width = 400
screen_height = 400
screen = pygame.display.set_mode((screen_width, screen_height)) # A 400x400 window
clock = pygame.time.Clock()

# 2. The Actor (X, Y, Width, Height)
paddle_width,paddle_height = 15,100
ball_width,ball_height = 10,10

left_paddle = pygame.Rect(10,screen_height/2-paddle_height/2,paddle_width,paddle_height)
right_paddle = pygame.Rect(screen_width-10-paddle_width,screen_height/2-paddle_height/2,paddle_width,paddle_height)
ball = pygame.Rect(screen_width/2-ball_width,screen_height/2-ball_height/2,ball_width,ball_height)

paddle_speed = 7
ball_speed_x = 5
ball_speed_y = 5


# 3. The Loop
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()


    ball.x += ball_speed_x
    ball.y += ball_speed_y

    keys = pygame.key.get_pressed()

    if keys[pygame.K_w]:
        left_paddle.y -= paddle_speed
    if keys[pygame.K_s]:
        left_paddle.y += paddle_speed

    if keys[pygame.K_UP]:
        right_paddle.y -= paddle_speed
    if keys[pygame.K_DOWN]:
        right_paddle.y += paddle_speed

    if right_paddle.top <= 0:
        right_paddle.top = 0
    if right_paddle.bottom >= screen_height:
        right_paddle.bottom = screen_height
    
    if left_paddle.top <= 0:
        left_paddle.top = 0
    if left_paddle.bottom >= screen_height:
        left_paddle.bottom = screen_height

    if ball.top <= 0 or ball.bottom >= screen_height:
        ball_speed_y *= -1
    if ball.colliderect(left_paddle) or ball.colliderect(right_paddle):
        ball_speed_x *= -1
    
    if ball.left <= 0 or ball.right >= screen_width:
        ball.center = (screen_width/2,screen_height/2)
    
    # Turn the background black
    screen.fill((0, 0, 0))
    
    # Draw the box in red (RGB: 255 red, 0 green, 0 blue)
    pygame.draw.rect(screen, (255, 255, 255), left_paddle)
    pygame.draw.rect(screen, (255,255,255), right_paddle)
    pygame.draw.rect(screen, (255,255,255), ball)
    
    # Push it to the screen
    pygame.display.flip()

    clock.tick(60)