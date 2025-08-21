from typing import Tuple, List

# config.py

# Simulation settings
FPS: int = 60
STEPS_PER_FRAME: int = 100
COEFF: float = 0.9

# Screen settings
WIDTH: int = 1280
HEIGHT: int = 720

# Colors (RGB tuples)
WHITE: Tuple[int, int, int]  = (255, 255, 255)
BLACK: Tuple[int, int, int]  = (0, 0, 0)
RED: Tuple[int, int, int]    = (255, 0, 0)
GREEN: Tuple[int, int, int]  = (0, 255, 0)
BLUE: Tuple[int, int, int]   = (0, 0, 255)
PURPLE: Tuple[int, int, int] = (200, 0, 200)

COLORS: List[Tuple[int, int, int]] = [RED, GREEN, BLUE, PURPLE]
