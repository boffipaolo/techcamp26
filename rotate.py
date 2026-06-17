import sys
import pygame
from time import sleep

# Summon the gods of gaming to initialize our display
pygame.init()

# Create our stage (800x600 pixels of pure potential)
screen = pygame.display.set_mode((800, 600))

# The cat's starting coordinates and its current 'physics' state
x = 50
y = 10
vx = 0
vy = 0  # Our cat's vertical velocity (currently suffering from gravity)

birdAngle = 0  # A hopeful variable, currently waiting for its time to shine

flapping = False  # The 'anti-spam' guard to prevent infinite flight

# Load the feline asset and give it a reasonable size
birdImg = pygame.image.load("gatto.png")
bird = pygame.transform.scale(birdImg, (250, 241))
bird = pygame.transform.rotate(bird, birdAngle)
bird_og = bird

running = True
while running:
    # Check if the user is trying to escape our grasp (hitting the 'X' button)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # If space is pressed and we aren't currently holding the key down
    if keys[pygame.K_SPACE] and flapping == False:
        vy = -20  # Give the cat a boost of upward ambition
        flapping = True

    # Reset the flap state when the key is released so we can flap again
    if not keys[pygame.K_SPACE]:
        flapping = False

    # Clear the screen to prevent the 'trail of infinite cats' effect
    screen.fill((180, 180, 180))

    # Place our protagonist on the canvas
    # birdAngle = vy * -2
    # bird = pygame.transform.rotate(birdImg, birdAngle)
    birdAngle = vy * -2
    bird = pygame.transform.rotate(bird_og, birdAngle)
    screen.blit(bird, (x, y))

    # Apply the laws of physics: position changes by velocity
    x = x + vx
    y = y + vy

    # Gravity: the constant reminder that what goes up must come down
    vy = vy + 1

    # Updates the frame to the monitor
    pygame.display.update()

    # Throttle the loop so the cat doesn't reach light-speed
    sleep(1 / 25)

# Clean up after ourselves like polite programmers
pygame.quit()
sys.exit()