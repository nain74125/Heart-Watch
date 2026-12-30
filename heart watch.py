import math
import time
import turtle
from datetime import datetime

# Data bounds matching the reference plot
X_MIN, X_MAX = -3.0, 3.0
Y_MIN, Y_MAX = -2.0, 3.0

# Frame centered around (0, 0) in turtle screen coordinates
FRAME_HALF_W = 290
FRAME_BOTTOM = -180
FRAME_TOP = 190

# Animation settings
WAVE_FREQ = 22.0
WAVE_SAMPLES = 1600
FRAME_DELAY = 0.05
ANIMATE_WAVE = True


def data_to_screen(x, y):
    sx = ((x - X_MIN) / (X_MAX - X_MIN) - 0.5) * (2 * FRAME_HALF_W)
    sy = FRAME_BOTTOM + (y - Y_MIN) / (Y_MAX - Y_MIN) * (FRAME_TOP - FRAME_BOTTOM)
    return sx, sy


def heart_y(x, freq=WAVE_FREQ, phase=0.0):
    """Heart-wave curve: y = |x|^(2/3) + 0.9 * sqrt(3.3 - x^2) * sin(freq * x + phase)."""
    radicand = 3.3 - x * x
    if radicand < 0:
        return None
    return (abs(x) ** (2.0 / 3.0)) + 0.9 * math.sqrt(radicand) * math.sin(freq * x + phase)


def build_heart_segments(phase=0.0, freq=WAVE_FREQ, samples=WAVE_SAMPLES):
    """Return contiguous segments of screen coordinates for the heart-wave curve."""
    x_bound = math.sqrt(3.3)
    segments = []
    current = []

    for i in range(samples + 1):
        x = -x_bound + (2.0 * x_bound) * (i / samples)
        y = heart_y(x, freq=freq, phase=phase)
        if y is None:
            if len(current) >= 2:
                segments.append(current)
            current = []
            continue
        current.append(data_to_screen(x, y))

    if len(current) >= 2:
        segments.append(current)
    return segments


def draw_axes_and_frame():
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.speed(0)
    pen.pencolor("#222222")
    pen.pensize(1.5)

    # Centered plot box
    pen.penup()
    pen.goto(*data_to_screen(X_MIN, Y_MIN))
    pen.pendown()
    for x, y in [
        (X_MAX, Y_MIN),
        (X_MAX, Y_MAX),
        (X_MIN, Y_MAX),
        (X_MIN, Y_MIN),
    ]:
        pen.goto(*data_to_screen(x, y))

    # X ticks (-3 to 3)
    for val in range(-3, 4):
        sx, sy = data_to_screen(val, Y_MIN)
        pen.penup()
        pen.goto(sx, sy)
        pen.pendown()
        pen.goto(sx, sy - 6)
        pen.penup()
        pen.goto(sx, sy - 22)
        pen.write(str(val), align="center", font=("Arial", 10, "normal"))

    # Y ticks (-2 to 3)
    for val in range(-2, 4):
        sx, sy = data_to_screen(X_MIN, val)
        pen.penup()
        pen.goto(sx, sy)
        pen.pendown()
        pen.goto(sx - 6, sy)
        pen.penup()
        pen.goto(sx - 12, sy - 6)
        pen.write(str(val), align="right", font=("Arial", 10, "normal"))


def center_canvas(screen, width=820, height=560):
    """Keep turtle's (0, 0) centered in the visible window without scrollbars."""
    canvas = screen.getcanvas()
    half_w, half_h = width // 2, height // 2
    canvas.config(scrollregion=(-half_w, -half_h, half_w, half_h))
    canvas.xview_moveto(0.5)
    canvas.yview_moveto(0.5)
    return canvas


def create_hud_items(canvas):
    lx, ly = data_to_screen(-2.78, 2.55)
    love_id = canvas.create_text(
        lx,
        -ly,  # Tkinter canvas y is inverted relative to turtle
        text="LOVE = 00.0s",
        anchor="w",
        fill="#222222",
        font=("Arial", 11, "normal"),
    )

    clock_y = FRAME_BOTTOM - 52
    clock_id = canvas.create_text(
        0,
        -clock_y,
        text="",
        anchor="center",
        fill="#111111",
        font=("Arial", 12, "bold"),
    )
    return love_id, clock_id


def render_wave_canvas(canvas, line_ids, phase):
    segments = build_heart_segments(phase=phase)

    # Reuse existing canvas line items when segment counts match
    if len(line_ids) == len(segments):
        for item_id, pts in zip(line_ids, segments):
            coords = []
            for sx, sy in pts:
                coords.extend((sx, -sy))
            canvas.coords(item_id, *coords)
        return line_ids

    for item_id in line_ids:
        canvas.delete(item_id)

    new_ids = []
    for pts in segments:
        coords = []
        for sx, sy in pts:
            coords.extend((sx, -sy))
        item_id = canvas.create_line(
            *coords,
            fill="#ff1a1a",
            width=1.5,
            smooth=False,
        )
        new_ids.append(item_id)
    return new_ids


def main():
    win_w, win_h = 820, 560
    screen = turtle.Screen()
    screen.setup(win_w, win_h)
    screen.bgcolor("#ffffff")
    screen.title("Heart Wave & Live Time - Turtle")
    screen.tracer(0)

    canvas = center_canvas(screen, win_w, win_h)
    draw_axes_and_frame()
    love_id, clock_id = create_hud_items(canvas)

    line_ids = []
    running = True

    def on_close():
        nonlocal running
        running = False
        try:
            screen.bye()
        except turtle.Terminator:
            pass

    root = screen.getcanvas().winfo_toplevel()
    root.protocol("WM_DELETE_WINDOW", on_close)

    try:
        while running:
            now = datetime.now()
            live_sec = now.second + now.microsecond / 1_000_000
            phase = math.sin(live_sec * 0.4) * 0.15 if ANIMATE_WAVE else 0.0

            line_ids = render_wave_canvas(canvas, line_ids, phase)
            canvas.itemconfigure(love_id, text=f"LOVE = {live_sec:04.1f}s")
            canvas.itemconfigure(clock_id, text=now.strftime("%Y-%m-%d   %H:%M:%S"))

            screen.update()
            time.sleep(FRAME_DELAY)
    except (turtle.Terminator, KeyboardInterrupt, Exception):
        pass


if __name__ == "__main__":
    main()