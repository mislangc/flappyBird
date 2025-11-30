import pygame, sys, random

SCREEN_WIDTH = 360
SCREEN_HEIGHT = 640

bird_x = SCREEN_WIDTH/8
bird_y = SCREEN_HEIGHT/2
bird_width = 34 # 17/12
bird_height = 24

class Bird(pygame.Rect):
    def __init__(self, image):
        pygame.Rect.__init__(self, bird_x, bird_y, bird_width, bird_height)
        self.image = image

pipe_x = SCREEN_WIDTH
pipe_y = 0
pipe_width = 64
pipe_height = 512

class Pipe(pygame.Rect):
    def __init__(self, image):
        pygame.Rect.__init__(self, pipe_x, pipe_y, pipe_width, pipe_height)
        self.image = image
        self.passed = False

# Game images
background_image = pygame.image.load("images/flappybirdbg.png")
bird_image = pygame.image.load("images/flappybird.png")
bird_image = pygame.transform.scale(bird_image, (bird_width, bird_height))
top_pipe_image = pygame.image.load("images/toppipe.png")
top_pipe_image = pygame.transform.scale(top_pipe_image, (pipe_width, pipe_height))
bottom_pipe_image = pygame.image.load("images/bottompipe.png")
bottom_pipe_image = pygame.transform.scale(bottom_pipe_image, (pipe_width, pipe_height))

bird = Bird(bird_image)
pipes = []
velocity_x = -2
velocity_y = 0
gravity = 0.4
score = 0
highscore = 0
game_over = False

def draw():
    screen.blit(background_image, (0, 0))
    screen.blit(bird.image, bird) 

    for pipe in pipes:
        screen.blit(pipe.image, pipe)
    
    text_str_score = str(int(score))
    text_str_highscore = str(int(highscore))

    if game_over:
        text_str_score = "Game Over: " + text_str_score + " Highscore: " + text_str_highscore

    text_font = pygame.font.SysFont("Comic Sans MS", 25)
    text_render = text_font.render(text_str_score, True, "white")
    screen.blit(text_render, (5, 0))

def move():
    global velocity_y, score, game_over, highscore
    velocity_y += gravity         
    bird.y += velocity_y
    bird.y = max(bird.y, 0)

    if bird.y > SCREEN_HEIGHT:
        game_over = True
        if score > highscore:
            highscore = score
        return

    for pipe in pipes:
        pipe.x += velocity_x

        if not pipe.passed and bird.x > pipe.x + pipe.width:
            score += 0.5
            pipe.passed = True
        
        if bird.colliderect(pipe):
            game_over = True
            if score > highscore:
                highscore = score
            return
        
    while len(pipes) > 0 and pipes[0].x + pipe_width < -pipe_width:
        pipes.pop(0)     

def create_pipes():
    random_pipe_y = pipe_y - pipe_height/4 - random.random()*(pipe_height/2)
    opening_space = SCREEN_HEIGHT/4

    top_pipe = Pipe(top_pipe_image)
    top_pipe.y = random_pipe_y
    pipes.append(top_pipe)

    bottom_pipe = Pipe(bottom_pipe_image)
    bottom_pipe.y = top_pipe.y + top_pipe.height + opening_space
    pipes.append(bottom_pipe)

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()

create_pipes_timer = pygame.USEREVENT + 0
pygame.time.set_timer(create_pipes_timer, 1500)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type == create_pipes_timer and not game_over:
            create_pipes()

        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_SPACE, pygame.K_w):
                velocity_y = -6
        
                if game_over:
                    bird.y = bird_y
                    pipes.clear()
                    score = 0
                    game_over = False

    if not game_over:
        move()
        draw()
        pygame.display.update()
        clock.tick(60) # 60 fps