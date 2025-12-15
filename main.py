import pygame,random
import sys

WINDOW_W, WINDOW_H = 640, 720
TOP_MARGIN = 80
GAP_TEXT_TO_GRID = 20
FPS = 60
WINDOW_TEXT = "My grid game"
GRID_SIZE_X = 6                  # 9x9 cells
GRID_SIZE_Y = 4
CELL_SIZE = 80                 # pixels per cell
LINE_THICKNESS_THIN = 2
TEXT = "My game title"
FONT_SIZE = 48
GREEN = (0, 255, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
# Layout: grid centered; text centered above it
GRID_W = GRID_SIZE_X * CELL_SIZE
GRID_H = GRID_SIZE_Y * CELL_SIZE

def DrawGrid():
  # Grid lines: 9x9 cells -> 10 lines each direction
  for i in range(GRID_SIZE_X + 1):
    # vertical line
    x = grid_x0 + i * CELL_SIZE
    pygame.draw.line(screen, BLACK, (x, grid_y0), (x, grid_y0 + GRID_H), LINE_THICKNESS_THIN)
    
  for i in range(GRID_SIZE_Y + 1):  
    # horizontal line
    y = grid_y0 + i * CELL_SIZE
    pygame.draw.line(screen, BLACK, (grid_x0, y), (grid_x0 + GRID_W, y), LINE_THICKNESS_THIN)

pygame.init()
screen = pygame.display.set_mode((WINDOW_W, WINDOW_H))
pygame.display.set_caption(WINDOW_TEXT)
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, FONT_SIZE)
text_surf = font.render(TEXT, True, (0, 0, 0))
text_rect = text_surf.get_rect(center=(WINDOW_W // 2, TOP_MARGIN + text_surf.get_height() // 2))
grid_x0 = (WINDOW_W - GRID_W) // 2
grid_y0 = text_rect.bottom + GAP_TEXT_TO_GRID

running = True
while running:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      running = False
    if event.type == pygame.MOUSEBUTTONDOWN:
      if event.button == 1:
        click_x, click_y = event.pos
        print("mouse x : " + str(click_x))
        print("mouse y : " + str(click_y))
        
  # Background
  screen.fill(WHITE)

  # Text (centered above grid)
  screen.blit(text_surf, text_rect)

  DrawGrid()

  

  
  pygame.display.flip()
  clock.tick(FPS)

pygame.quit()
sys.exit()
