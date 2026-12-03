"""
Graphical grid logic and image loading adapted from Eddie Sharick's YouTube tutorial: ["https://youtu.be/EnYui0e73Rs"]
and 
"""
import pygame
import chess
from sys import exit


DIM = 8
WIDTH = 650
HEIGHT = 512
S_SIZE = HEIGHT // DIM

IMGS = {}

def load_images():
    pieces = {'P':'wP', 'R':'wR', 'N':'wN', 'B':'wB', 'Q':'wQ', 'K':'wK', 'p':'bP', 'r':'bR', 'n':'bN', 'b':'bB', 'q':'bQ', 'k':'bK'}
    for piece, fname in pieces.items():
        IMGS[piece] = pygame.transform.scale(pygame.image.load(f"images/{fname}.png"), (S_SIZE,S_SIZE))

def grid_to_square(row, col):

    rank = (DIM - 1) - row
    file  = col 

    return chess.square(file, rank)

def square_to_grid(squ):

    row = (DIM - 1) - chess.square_rank(squ)
    col = chess.square_file(squ)

    return (row, col)

def main():

    board = chess.Board()
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("CS50x Chess")
    clock = pygame.time.Clock()
    load_images()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
        draw_gamestate(screen, board)
        pygame.display.flip()
        clock.tick(60)

def draw_gamestate(screen, board):
    
    draw_board(screen)

    draw_pieces(screen, board)

def draw_board(screen):
    clrs = [pygame.Color((235, 236, 208)), pygame.Color((119, 149, 86))]
    
    for r in range(DIM):
        for c in range(DIM):
            clr = clrs[((r + c)%2)]
            pygame.draw.rect(screen, clr, pygame.Rect(c*S_SIZE, r*S_SIZE, S_SIZE, S_SIZE))

def draw_pieces(screen, board):
    for r in range(DIM):
        for c in range(DIM):
            piece = board.piece_at(grid_to_square(r, c))
            if piece is not None:
                piece = piece.symbol()
                screen.blit(IMGS[piece],(c*S_SIZE, r*S_SIZE))

def try_move(board, st_sq, en_sq, promo=None):

    move = chess.Move(st_sq, en_sq, promo)

    if move in board.legal_moves:
        board.push(move)
        return True

    elif promo is None:
        p_move = chess.Move(st_sq, en_sq, chess.QUEEN)

        if p_move in board.legal_moves:
            board.push(p_move)
            return True

    return False
        


if __name__ == "__main__":
    main()
        
