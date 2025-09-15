"""Calculates how many bricks are needed to lay a wall of a certain volume.
The bricks are laid so that the rows alternate
"""


from bricks import calculate_bricks_needed


brick_lwh = (250, 120, 65)
mortar = 10
wall_lwh = (10000, 510, 3000)


print(calculate_bricks_needed(*brick_lwh, mortar, *wall_lwh))