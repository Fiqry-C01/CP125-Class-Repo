def check_collision(x1, y1, w1, h1, x2, y2, w2, h2):
    """
    Checks if two rectangles are colliding (overlapping).
    """

    # Check if rectangles are NOT overlapping
    if (x1 + w1 <= x2 or      # Rect 1 is left of Rect 2
        x1 >= x2 + w2 or      # Rect 1 is right of Rect 2
        y1 + h1 <= y2 or      # Rect 1 is above Rect 2
        y1 >= y2 + h2):       # Rect 1 is below Rect 2

        return False

    # Otherwise, they are overlapping
    return True
