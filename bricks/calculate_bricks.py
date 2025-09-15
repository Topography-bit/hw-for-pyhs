"""Calculate functions

Top-down

Functions:
calculate_bricks_needed(),
calculate_wall_volume(),
calculate_effective_brick_volume()
"""


import math


def calculate_bricks_needed(length_brick: int, thickness_brick: int, height_brick: int, mortar: int | float,
                            length_wall: int, thickness_wall: int, height_wall: int
                            ) -> int:
    
    """Сalculates how many bricks are needed to build a wall. 
    Takes the dimensions of the brick first, 
    then the dimensions of the mortar, and then the dimensions of the wall

    args :
        length_brick, thickness_brick, height_brick: int 
        mortar: int | float,
        length_wall, thickness_wall, height_wall: int
    returns:
        int: bricks are needed to build up the wall
    """

    effective_brick_volume = calculate_effective_brick_volume(length_brick, thickness_brick, height_brick, mortar)
    wall_volume = calculate_wall_volume(length_wall, thickness_wall, height_wall)

    return math.ceil(wall_volume / effective_brick_volume)


def calculate_wall_volume(
    length_wall: int, thickness_wall: int, height_wall: int
) -> int:
    
    """Calculates wall volume

    args:
        length (int): len of a wall
        thickness (int): thickness of a wall
        height (int): height of a wall

    returns:
        float | int: volume of a wall
    """

    return length_wall * thickness_wall * height_wall


def calculate_effective_brick_volume(
    length_brick: int, thickness_brick: int, height_brick: int, mortar: int | float
) -> int | float:
    
    """Calculates the volume of bricks taking into account the mortar

    args:
        length_brick (int): len of a brick
        thickness_brick (int): thickness of a brick
        height_brick (int): height of a brick
        mortar (int | float)

    returns:
        int | float: effective_brick_volume
    """
    
    return (length_brick + mortar) * (thickness_brick + mortar) * (height_brick + mortar)

