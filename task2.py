import matplotlib.pyplot as plt
import numpy as np


def draw_pythagoras_tree(ax, x, y, angle, length, level, max_level):
    """
    Draws Pythagoras tree fractal using recursion

    Parameters:
        ax: Matplotlib axes object
        x(float): Starting x coordinate
        y(float): Starting y coordinate
        angle(float): Branch angle in radians
        length(float): Branch length
        level(int): Current recursion level
        max_level(int): Maximum recursion depth
    """
    # base case: stop if reached max level
    if level > max_level:
        return
    
    # calculate end point of current branch
    x_end = x + length * np.sin(angle)
    y_end = y + length * np.cos(angle)
    
    # calculate color based on level (gradient from brown to green)
    color_ratio = level / max_level if max_level > 0 else 0
    color = (0.55 - 0.35 * color_ratio, 0.27 + 0.53 * color_ratio, 0.07)
    
    # calculate line width (thicker at base, thinner at top)
    line_width = max(1, (max_level - level + 1) * 0.8)
    
    # draw current branch
    ax.plot([x, x_end], [y, y_end], color=color, linewidth=line_width)
    
    # calculate new length for child branches
    new_length = length * 0.7
    
    # branch angle (45 degrees = pi/4)
    branch_angle = np.pi / 4
    
    # recursive calls for left and right branches
    draw_pythagoras_tree(ax, x_end, y_end, angle - branch_angle, new_length, level + 1, max_level)
    draw_pythagoras_tree(ax, x_end, y_end, angle + branch_angle, new_length, level + 1, max_level)


def create_pythagoras_tree(recursion_level):
    """
    Creates and displays Pythagoras tree fractal

    Parameters:
        recursion_level(int): Depth of recursion (recommended 1-15)

    Returns:
        bool: True if tree created successfully, False otherwise.
    """
    # validation of input data
    if recursion_level < 0 or recursion_level > 20:
        print("Помилка: рівень рекурсії має бути від 0 до 20")
        return False
    
    # create figure and axes
    fig, ax = plt.subplots(figsize=(10, 10))
    
    # set background color
    ax.set_facecolor('white')
    
    # draw tree starting from bottom center
    draw_pythagoras_tree(
        ax=ax,
        x=0,
        y=0,
        angle=0,
        length=1,
        level=0,
        max_level=recursion_level
    )
    
    # configure plot
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(f'Дерево Піфагора (рівень рекурсії: {recursion_level})', fontsize=14)
    
    # adjust view limits
    ax.set_xlim(-3, 3)
    ax.set_ylim(-0.5, 4)
    
    # save figure
    filename = f'pythagoras_tree_level_{recursion_level}.png'
    plt.show()
    # plt.savefig(filename, dpi=150, bbox_inches='tight', facecolor='white')
    # plt.close()
    
    # print(f"✅ Дерево Піфагора збережено: {filename}")
    return True


def get_user_input():
    """
    Gets recursion level from user input

    Returns:
        int: Recursion level entered by user.
    """
    print("=" * 50)
    print("ФРАКТАЛ 'ДЕРЕВО ПІФАГОРА'")
    print("=" * 50)
    print("\nРекомендовані рівні рекурсії:")
    print("  1-5   - простий малюнок")
    print("  6-10  - детальне дерево")
    print("  11-15 - дуже детальне дерево")
    print("-" * 50)
    
    while True:
        try:
            level = int(input("\nВведіть рівень рекурсії (0-20): "))
            if 0 <= level <= 20:
                return level
            else:
                print("Помилка: введіть число від 0 до 20")
        except ValueError:
            print("Помилка: введіть ціле число")


if __name__ == "__main__":
    # get recursion level from user
    RECURSION_LEVEL = get_user_input()
    
    # create and save tree
    create_pythagoras_tree(RECURSION_LEVEL)