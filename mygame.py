BOARD_WIDTH = 800
BOARD_HEIGHT = 800
NUM_GRID = 4
GRID_SIZE = BOARD_WIDTH // NUM_GRID
TILE_MARGIN = 5

BG_COLOR = (190, 170, 160)


def draw_cell(screen, row, column, color):
    rect = pygame.Rect(column*GRID_SIZE+TILE_MARGIN,
                       row*GRID_SIZE + TILE_MARGIN,
                       GRID_SIZE-TILE_MARGIN*2,
                       GRID_SIZE-TILE_MARGIN*2)
    pygame.draw.rect(screen, color, rect)


def render_board(screen):
    screen.fill(BG_COLOR)

    for row in range(NUM_GRID):
        for column in range(NUM_GRID):
            draw_cell(screen, row, column, (60, 58, 50))


if __name__ == "__main__":
    # Example file showing a basic pygame "game loop"
    import pygame

    # pygame setup
    pygame.init()
    screen = pygame.display.set_mode((BOARD_WIDTH, BOARD_HEIGHT))
    clock = pygame.time.Clock()
    running = True

    while running:
        # poll for events
        # pygame.QUIT event means the user clicked X to close your window
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # fill the screen with a color to wipe away anything from last frame
        render_board(screen)

        # RENDER YOUR GAME HERE

        # flip() the display to put your work on screen
        pygame.display.flip()

        clock.tick(60)  # limits FPS to 60

    pygame.quit()
