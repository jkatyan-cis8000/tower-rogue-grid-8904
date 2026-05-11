import curses


def get_player_input() -> str:
    """
    Read input and return direction or None.
    Returns: 'w', 'a', 's', 'd', or '' for no input.
    """
    ch = curses.getch()
    if ch == ord('w') or ch == ord('W'):
        return 'w'
    elif ch == ord('a') or ch == ord('A'):
        return 'a'
    elif ch == ord('s') or ch == ord('S'):
        return 's'
    elif ch == ord('d') or ch == ord('D'):
        return 'd'
    return ''
