import curses


def init_ui() -> curses.window:
    """Initialize curses UI and return main window."""
    win = curses.initscr()
    curses.noecho()
    curses.cbreak()
    curses.curs_set(0)
    win.nodelay(True)
    return win


def render_game(win: curses.window, game_map: list[list[str]], player_pos: tuple[int, int]) -> None:
    """Render game map and player position."""
    win.clear()
    height, width = win.getmaxyx()
    
    for y, row in enumerate(game_map):
        if y >= height - 1:
            break
        for x, tile in enumerate(row):
            if x < width - 1:
                win.addch(y, x, tile)
    
    py, px = player_pos
    if py < height - 1 and px < width - 1:
        win.addch(py, px, '@')
    
    win.refresh()


def render_stats(win: curses.window, player_hp: int, player_max_hp: int, level: int) -> None:
    """Render player stats panel at bottom of screen."""
    height, _ = win.getmaxyx()
    stats_line = f"HP: {player_hp}/{player_max_hp}  Level: {level}"
    
    if height >= 2:
        win.addstr(height - 2, 0, stats_line[:win.getmaxyx()[1] - 1])
        win.addstr(height - 1, 0, "-" * (win.getmaxyx()[1] - 1))
    win.refresh()


def render_message(win: curses.window, message: str) -> None:
    """Render message at bottom of screen."""
    height, width = win.getmaxyx()
    if height >= 2:
        win.addstr(height - 2, 0, message[:width - 1].ljust(width - 1))
    win.refresh()


def cleanup_ui() -> None:
    """Cleanup curses UI and restore terminal state."""
    curses.nocbreak()
    curses.echo()
    curses.curs_set(1)
    curses.endwin()
