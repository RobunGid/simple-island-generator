import numpy as np
from matplotlib.pyplot import imshow, show
from matplotlib.colors import to_rgb

def name_to_rgb(name: str):
    rgb_list = to_rgb(name)
    rgb_array = np.array(rgb_list) * 255
    color = rgb_array.astype("uint8")
    return color

SEA = name_to_rgb("blue")
EARTH = name_to_rgb("green")

MOVES = ((1, 0), (-1, 0), (0, 1), (0, -1))

def generate_island(rows, cols, grow_chance):
    grid = np.full(
        (rows, cols, 3),
        SEA,
        dtype=np.uint8
    )
    seeds = {(rows // 2, cols // 2)}
    
    while seeds:
        next_seeds = set()
        
        for row, col in seeds:
            grid[row, col] = EARTH
            
            if np.random.rand() >= grow_chance:
                continue
            
            for row_shift, col_shift in MOVES:
                new_row = row + row_shift
                new_col = col + col_shift
                seed = (new_row, new_col)
                
                if (seed in seeds) or (seed in next_seeds) or (
                    not (0 <= new_row < rows)) or (not (0 <= new_col < cols)
                ) or (
                    np.array_equal(
                        grid[new_row, new_col],
                        EARTH
                    )
                ):
                    continue
                
                next_seeds.add(seed)
        
        seeds = next_seeds
    
    return grid

imshow(generate_island(200, 200, 0.61))
show()