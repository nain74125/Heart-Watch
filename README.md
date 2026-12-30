# 🐍 Python Animations & Turtle Drawing Collection (`README.md`)

A complete single-file reference containing setup instructions, documentation, troubleshooting, and full copyable source code for all Python programs from this session:
1. **Heart Wave & Live Clock (`heart watch.py`)** — Real-time Turtle/Tkinter animation
2. **Matplotlib `LOVE` Heart Animation (`love_watch.py`)** — Original & warning-free versions
3. **The Monkey King Real-Time Animation (`monkey_king_watch.py`)** — Matplotlib `FuncAnimation`
4. **The Monkey King Turtle Drawing (`monkey_king.py`)**
5. **Pikachu Turtle Drawing (`draw-pikachu.py`)** — Original & Ice-Blue Variant
6. **Totoro Turtle Drawing (`totoro.py`)**
7. **Kung Fu Panda Turtle Drawing (`kungfu_panda.py`)**
8. **Bonus Reference** — Streaming info for *The Untamed* (2019) in Hindi

---

## 📋 Requirements & Setup

### 1. Python Version
- **Python 3.8+** recommended.

### 2. Install External Libraries (only needed for Matplotlib animations)
```bash
pip install numpy matplotlib pillow
```

> **Note on ImageMagick**: If you see `MovieWriter imagemagick unavailable; using Pillow instead.`, you do not need ImageMagick. Simply use `writer='pillow'` in `ani.save(...)`.

### 3. Tkinter (for Turtle programs)
- **Windows / macOS**: Included with standard Python installers.
- **Linux (Ubuntu/Debian)**:
  ```bash
  sudo apt-get install python3-tk
  ```

---

# 1. ❤️ Heart Wave & Live Clock (`heart watch.py`)

A real-time Python animation built with `turtle` and `tkinter`. It draws the mathematical heart-wave curve:
\[
y = |x|^{2/3} + 0.9\sqrt{3.3 - x^2}\sin(\text{freq}\cdot x + \text{phase})
\]
with a pulsing wave phase, `LOVE = XX.Xs` counter, and live system clock.

## How to Run
```bash
python "heart watch.py"
```

## Configuration Constants
| Constant | Default | Description |
| :--- | :--- | :--- |
| `WAVE_FREQ` | `22.0` | Frequency inside the sine wave |
| `WAVE_SAMPLES` | `1600` | Curve sampling resolution |
| `FRAME_DELAY` | `0.05` | Frame sleep delay in seconds (~20 FPS) |
| `ANIMATE_WAVE` | `True` | `False` freezes pulse while keeping clock running |
| `X_MIN`, `X_MAX` | `-3.0`, `3.0` | Horizontal plot bounds |
| `Y_MIN`, `Y_MAX` | `-2.0`, `3.0` | Vertical plot bounds |
| `FRAME_HALF_W` | `290` | Half-width of plot frame in pixels |

## Full Source Code (`heart watch.py`)
```python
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
```

---

# 2. 📈 Matplotlib `LOVE` Heart Animation (`love_watch.py`)

## Original Screenshot Version
```python
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
fig, ax = plt.subplots()
ln, = ax.plot([], [], '-',color='r', lw=1)
time_template = 'LOVE = %.1fs'
time_text = ax.text(0.05, 0.9, '', transform=ax.transAxes)
def init():
    ax.set_xlim(-3,3)
    ax.set_ylim(-2, 3)
    return ln,
def update(ii):
    xdata, ydata = [], []
    for i in range(0,183):
        xi=(182-i)/100
        xdata.append(0.01*i-1.82)
        yi=(xi**(2/3))+(0.9*(3.3-xi**2)**0.5)*np.cos(ii*(np.pi)*xi)
        if type(yi)=='complex':
            yi=np.around(abs(yi),decimals=4)
        yi=np.around(yi, decimals=3)
        ydata.append(yi)

    for i in range(0,182):
        xi=i/100
        xdata.append(xi)
        yi=(xi**(2/3))+(0.9*(3.3-xi**2)**0.5)*np.cos(ii*(np.pi)*xi)
        if type(yi)=='complex':
            yi=np.around(abs(yi),decimals=4)
        yi=np.around(yi, decimals=3)
        ydata.append(yi)
    ln.set_data(xdata, ydata)
    time_text.set_text(time_template %(ii))
    return ln,
ani = FuncAnimation(fig, update,  np.linspace(0, 13.14, 100),init_func=init, interval=100)
ani.save('love.gif', writer='imagemagick', fps=60)
plt.show()
```

## Fixed Version (No `ComplexWarning`, Uses Pillow)
```python
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
fig, ax = plt.subplots()
ln, = ax.plot([], [], '-', color='r', lw=1)
time_template = 'LOVE = %.1fs'
time_text = ax.text(0.05, 0.9, '', transform=ax.transAxes)

def init():
    ax.set_xlim(-3, 3)
    ax.set_ylim(-2, 3)
    return ln,

def update(ii):
    xdata, ydata = [], []
    for i in range(0, 183):
        xi = (182 - i) / 100
        xdata.append(0.01 * i - 1.82)
        rad = max(0.0, 3.3 - xi ** 2)
        yi = (xi ** (2 / 3)) + (0.9 * (rad ** 0.5)) * np.cos(ii * (np.pi) * xi)
        yi = np.around(np.real(yi), decimals=3)
        ydata.append(float(yi))

    for i in range(0, 182):
        xi = i / 100
        xdata.append(xi)
        rad = max(0.0, 3.3 - xi ** 2)
        yi = (xi ** (2 / 3)) + (0.9 * (rad ** 0.5)) * np.cos(ii * (np.pi) * xi)
        yi = np.around(np.real(yi), decimals=3)
        ydata.append(float(yi))

    ln.set_data(xdata, ydata)
    time_text.set_text(time_template % (ii))
    return ln,

ani = FuncAnimation(fig, update, np.linspace(0, 13.14, 100), init_func=init, interval=100)
ani.save('love.gif', writer='pillow', fps=60)
plt.show()
```

---

# 3. 🐒 The Monkey King Real-Time Watch (`monkey_king_watch.py`)

Progressive real-time `FuncAnimation` inspired by *The Monkey King* poster. Draws background glow, red cape, twin pheasant feathers, crown, fierce monkey face, armor, hands, and golden staff.

```python
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Ellipse, Polygon

fig, ax = plt.subplots(figsize=(6.5, 8.5))
fig.patch.set_facecolor('#120800')
ax.set_facecolor('#120800')

time_template = 'MONKEY KING = %.1fs'
time_text = ax.text(
    0.04, 0.93, '', transform=ax.transAxes,
    fontsize=12, color='#FFD700', fontweight='bold'
)

strokes = []
shapes = []
feather_strokes = []

def add_stroke(x, y, color='#FFD700', lw=3, is_feather=False):
    sx = np.asarray(x, dtype=float)
    sy = np.asarray(y, dtype=float)
    strokes.append((sx, sy, color, lw))
    if is_feather:
        feather_strokes.append(len(strokes) - 1)

def add_poly(pts, facecolor, edgecolor='#1A0A00', lw=1.5, zorder=3):
    shapes.append(('poly', np.asarray(pts, dtype=float), facecolor, edgecolor, lw, zorder))

def add_ellipse(cx, cy, w, h, angle=0, facecolor='#D99B26', edgecolor='#1A0A00', lw=1.5, zorder=3):
    shapes.append(('ellipse', (cx, cy, w, h, angle), facecolor, edgecolor, lw, zorder))

def circle_pts(cx, cy, r, n=48, start=0, end=2 * np.pi):
    a = np.linspace(start, end, n)
    return cx + r * np.cos(a), cy + r * np.sin(a)

def ellipse_pts(cx, cy, rx, ry, angle_deg=0, n=60):
    a = np.linspace(0, 2 * np.pi, n)
    ang = np.deg2rad(angle_deg)
    x = rx * np.cos(a)
    y = ry * np.sin(a)
    xr = x * np.cos(ang) - y * np.sin(ang)
    yr = x * np.sin(ang) + y * np.cos(ang)
    return cx + xr, cy + yr

# 1. Background golden clouds / fire glow
for cx, cy, r in [(-1.2, 2.0, 1.1), (-0.3, 2.4, 0.9), (-1.8, 1.2, 0.85), (1.7, 2.1, 0.8)]:
    x, y = circle_pts(cx, cy, r)
    add_stroke(x, y, '#FFB300', 1.2)

# 2. Flowing Red Cape
add_poly([(-0.8, 1.15), (-2.35, 0.25), (-1.85, -1.35), (-0.45, -0.5)], '#8E0000', '#3E0000', 2, zorder=1)
add_poly([(0.8, 1.15), (2.35, 0.25), (1.85, -1.35), (0.45, -0.5)], '#B71C1C', '#3E0000', 2, zorder=1)

# 3. Twin Pheasant Feathers on Crown
add_stroke([-0.3, -0.85, -1.15], [1.55, 2.45, 2.85], '#D32F2F', 5, is_feather=True)
add_poly([(-1.22, 2.75), (-1.05, 2.98), (-0.92, 2.76)], '#1A1A1A', '#000000', 1, zorder=4)
add_stroke([0.3, 0.85, 1.15], [1.55, 2.45, 2.85], '#D32F2F', 5, is_feather=True)
add_poly([(1.22, 2.75), (1.05, 2.98), (0.92, 2.76)], '#1A1A1A', '#000000', 1, zorder=4)

# 4. Ears
add_ellipse(-0.82, 0.88, 0.42, 0.42, facecolor='#C88A3B', zorder=2)
add_ellipse(-0.80, 0.90, 0.22, 0.22, facecolor='#8C5320', zorder=3)
add_ellipse(0.82, 0.88, 0.42, 0.42, facecolor='#C88A3B', zorder=2)
add_ellipse(0.80, 0.90, 0.22, 0.22, facecolor='#8C5320', zorder=3)

# 5. Golden Fur Head + Spiky Tufts
x, y = circle_pts(0, 0.88, 0.78, 60)
add_stroke(x, y, '#D99B26', 4)
add_ellipse(0, 0.88, 1.55, 1.52, facecolor='#D99B26', zorder=2)

tufts = [
    [(-0.65, 1.45), (-0.82, 1.82), (-0.45, 1.62)],
    [(-0.30, 1.62), (-0.38, 2.02), (-0.10, 1.72)],
    [(0.10, 1.72), (0.28, 2.02), (0.35, 1.62)],
    [(0.45, 1.60), (0.78, 1.82), (0.65, 1.42)],
]
for pts in tufts:
    add_poly(pts, '#E6B03A', '#8C5320', 1, zorder=2)

# 6. Face Mask & Muzzle
add_ellipse(0, 0.96, 0.90, 0.80, facecolor='#F2C58A', zorder=3)
add_ellipse(0, 0.50, 0.72, 0.52, facecolor='#F7D3A3', zorder=4)
add_ellipse(-0.38, 0.58, 0.24, 0.20, facecolor='#E0A96D', zorder=4)
add_ellipse(0.38, 0.58, 0.24, 0.20, facecolor='#E0A96D', zorder=4)

# 7. Golden Crown + Red Jewel
add_poly([(-0.72, 1.38), (0.72, 1.38), (0.78, 1.54), (-0.78, 1.54)], '#FFD700', '#7A4B00', 2, zorder=5)
add_poly([(-0.22, 1.52), (0.0, 1.86), (0.22, 1.52)], '#D4AF37', '#7A4B00', 2, zorder=5)
add_ellipse(0, 1.64, 0.12, 0.12, facecolor='#C62828', zorder=6)

# 8. Fierce Brows & Eyes
add_poly([(-0.48, 1.18), (-0.07, 1.01), (-0.10, 0.95), (-0.52, 1.10)], '#6B3A12', '#3A1C00', 1, zorder=6)
add_poly([(0.48, 1.18), (0.07, 1.01), (0.10, 0.95), (0.52, 1.10)], '#6B3A12', '#3A1C00', 1, zorder=6)

for sx, gx in [(-0.29, 0.03), (0.29, -0.03)]:
    add_ellipse(sx, 0.96, 0.24, 0.24, facecolor='#FFFFFF', zorder=6)
    add_ellipse(sx + gx, 0.96, 0.13, 0.13, facecolor='#5C3317', zorder=7)
    add_ellipse(sx + gx, 0.95, 0.07, 0.07, facecolor='#000000', zorder=8)
    add_ellipse(sx + gx + 0.04, 1.01, 0.04, 0.04, facecolor='#FFFFFF', zorder=9)

# 9. Nose & Grinning Mouth with Fangs
add_ellipse(0, 0.78, 0.18, 0.11, facecolor='#D9945A', zorder=6)
add_ellipse(-0.05, 0.72, 0.07, 0.05, facecolor='#4A2508', zorder=7)
add_ellipse(0.05, 0.72, 0.07, 0.05, facecolor='#4A2508', zorder=7)

add_ellipse(0, 0.45, 0.64, 0.28, facecolor='#6E0D0D', zorder=6)
add_ellipse(0, 0.48, 0.50, 0.12, facecolor='#FFFFFF', zorder=7)
add_poly([(-0.23, 0.44), (-0.18, 0.25), (-0.12, 0.42)], '#FFFFFF', '#000000', 1, zorder=8)
add_poly([(0.23, 0.44), (0.18, 0.25), (0.12, 0.42)], '#FFFFFF', '#000000', 1, zorder=8)

# 10. Shoulder Armor & Chest Plate
for cx in (-1.08, 1.08):
    add_ellipse(cx, -0.18, 0.95, 0.95, facecolor='#8E0000', zorder=3)
    add_ellipse(cx, -0.18, 0.72, 0.72, facecolor='#D4AF37', zorder=4)
    add_ellipse(cx, -0.18, 0.50, 0.50, facecolor='#B71C1C', zorder=5)

add_poly([(-0.78, -0.15), (0.78, -0.15), (0.68, -1.75), (-0.68, -1.75)], '#7F0000', '#2A0000', 2, zorder=2)
add_poly([(-0.70, -0.15), (0.70, -0.15), (0.70, -0.34), (-0.70, -0.34)], '#FFD700', '#7A4B00', 1.5, zorder=3)
add_ellipse(0, -0.58, 0.44, 0.44, facecolor='#D4AF37', zorder=4)
add_ellipse(0, -0.58, 0.24, 0.24, facecolor='#4A2508', zorder=5)

# 11. Golden Staff (Ruyi Jingu Bang)
add_poly([(-2.45, -0.72), (2.45, -0.52), (2.45, -0.74), (-2.45, -0.94)], '#D4AF37', '#5C3A00', 2, zorder=10)
add_poly([(-2.45, -0.72), (-2.02, -0.69), (-2.02, -0.91), (-2.45, -0.94)], '#B71C1C', '#5C3A00', 1.5, zorder=11)
add_poly([(2.02, -0.56), (2.45, -0.52), (2.45, -0.74), (2.02, -0.78)], '#B71C1C', '#5C3A00', 1.5, zorder=11)

# 12. Furry Hands Gripping Staff
add_ellipse(-0.75, -0.88, 0.46, 0.46, facecolor='#C88A3B', zorder=12)
add_ellipse(-0.75, -0.84, 0.30, 0.30, facecolor='#E0A96D', zorder=13)
add_ellipse(0.58, -0.78, 0.46, 0.46, facecolor='#C88A3B', zorder=12)
add_ellipse(0.58, -0.74, 0.30, 0.30, facecolor='#E0A96D', zorder=13)

# 13. Title Text Oval at Bottom
x, y = ellipse_pts(0, -1.38, 1.35, 0.22, 0, 60)
add_stroke(x, y, '#FFD700', 2.5)

stroke_artists = []
for sx, sy, color, lw in strokes:
    ln, = ax.plot([], [], color=color, lw=lw, solid_capstyle='round', zorder=20)
    stroke_artists.append(ln)

shape_artists = []
for item in shapes:
    kind = item[0]
    if kind == 'ellipse':
        _, (cx, cy, w, h, angle), fc, ec, lw, zo = item
        patch = Ellipse((cx, cy), w, h, angle=angle, facecolor=fc, edgecolor=ec, lw=lw, zorder=zo)
    else:
        _, pts, fc, ec, lw, zo = item
        patch = Polygon(pts, closed=True, facecolor=fc, edgecolor=ec, lw=lw, zorder=zo)
    ax.add_patch(patch)
    shape_artists.append(patch)

aura = Circle((0, 0.2), 1.85, color='#FFD700', alpha=0.06, zorder=0)
ax.add_patch(aura)

frames_count = 100

def init():
    ax.set_xlim(-2.8, 2.8)
    ax.set_ylim(-2.2, 3.0)
    ax.axis('off')
    for ln in stroke_artists:
        ln.set_data([], [])
    for p in shape_artists:
        p.set_alpha(0)
    return stroke_artists + shape_artists + [time_text, aura]

def update(ii):
    total_items = len(shape_artists) + len(stroke_artists)
    progress = (ii + 1) / frames_count * total_items

    n_shapes = int(min(progress, len(shape_artists)))
    for idx, p in enumerate(shape_artists):
        p.set_alpha(1.0 if idx < n_shapes else 0.0)

    rem = max(0.0, progress - len(shape_artists))
    for idx, (sx, sy, color, lw) in enumerate(strokes):
        ln = stroke_artists[idx]
        if idx < int(rem):
            ln.set_data(sx, sy)
        elif idx == int(rem):
            frac = rem - int(rem)
            k = max(2, int(len(sx) * frac))
            ln.set_data(sx[:k], sy[:k])
        else:
            ln.set_data([], [])

    pulse = np.sin(ii * 0.25)
    aura.set_radius(1.80 + 0.10 * pulse)
    aura.set_alpha(0.07 + 0.03 * pulse)

    if len(feather_strokes) >= 2:
        i_left, i_right = feather_strokes[0], feather_strokes[1]
        stroke_artists[i_left].set_xdata([-0.3, -0.85 - 0.06 * pulse, -1.15 - 0.10 * pulse])
        stroke_artists[i_right].set_xdata([0.3, 0.85 + 0.06 * pulse, 1.15 + 0.10 * pulse])

    time_text.set_text(time_template % ii)
    return stroke_artists + shape_artists + [time_text, aura]

ani = FuncAnimation(
    fig,
    update,
    frames=frames_count,
    init_func=init,
    interval=80,
    blit=False,
    repeat=False
)

plt.tight_layout()
plt.show()
```

---

# 4. 🐵 The Monkey King Turtle Drawing (`monkey_king.py`)

Built in the same class/method style as the Pikachu turtle script.

```python
#! /usr/bin/env python3
# -*- coding: utf-8 -*-

import turtle

def getPosition(x, y):
    turtle.setx(x)
    turtle.sety(y)
    print(x, y)

class MonkeyKing:

    def __init__(self):
        self.t = turtle.Turtle()
        t = self.t
        t.pensize(3)
        t.speed(9)
        t.ondrag(getPosition)

    def noTrace_goto(self, x, y):
        self.t.penup()
        self.t.goto(x, y)
        self.t.pendown()

    def draw_poly(self, pts, color):
        t = self.t
        self.noTrace_goto(pts[0][0], pts[0][1])
        t.fillcolor(color)
        t.begin_fill()
        for px, py in pts[1:]:
            t.goto(px, py)
        t.goto(pts[0][0], pts[0][1])
        t.end_fill()

    def cape(self):
        t = self.t
        self.noTrace_goto(-80, 110)
        t.fillcolor('#B71C1C')
        t.begin_fill()
        t.seth(180)
        t.circle(120, 50)
        t.seth(250)
        t.fd(260)
        t.seth(15)
        t.fd(220)
        t.seth(95)
        t.fd(140)
        t.end_fill()

        self.noTrace_goto(80, 110)
        t.fillcolor('#C62828')
        t.begin_fill()
        t.seth(0)
        t.circle(-120, 50)
        t.seth(290)
        t.fd(260)
        t.seth(165)
        t.fd(220)
        t.seth(85)
        t.fd(140)
        t.end_fill()

    def feathers(self):
        t = self.t
        self.noTrace_goto(-30, 155)
        t.pencolor('#000000')
        t.fillcolor('#D32F2F')
        t.begin_fill()
        t.seth(125)
        t.fd(115)
        t.right(18)
        t.fd(45)
        t.right(35)
        t.fd(35)
        t.left(145)
        t.fd(145)
        t.end_fill()

        self.noTrace_goto(-108, 252)
        t.fillcolor('#1A1A1A')
        t.begin_fill()
        t.seth(120)
        t.fd(35)
        t.right(35)
        t.fd(16)
        t.left(140)
        t.fd(42)
        t.end_fill()

        self.noTrace_goto(30, 155)
        t.fillcolor('#D32F2F')
        t.begin_fill()
        t.seth(55)
        t.fd(115)
        t.left(18)
        t.fd(45)
        t.left(35)
        t.fd(35)
        t.right(145)
        t.fd(145)
        t.end_fill()

        self.noTrace_goto(108, 252)
        t.fillcolor('#1A1A1A')
        t.begin_fill()
        t.seth(60)
        t.fd(35)
        t.left(35)
        t.fd(16)
        t.right(140)
        t.fd(42)
        t.end_fill()

    def ears(self):
        t = self.t
        self.noTrace_goto(-98, 92)
        t.seth(0)
        t.fillcolor('#C88A3B')
        t.begin_fill()
        t.circle(24)
        t.end_fill()

        self.noTrace_goto(-96, 95)
        t.fillcolor('#8C5320')
        t.begin_fill()
        t.circle(13)
        t.end_fill()

        self.noTrace_goto(74, 92)
        t.seth(0)
        t.fillcolor('#C88A3B')
        t.begin_fill()
        t.circle(24)
        t.end_fill()

        self.noTrace_goto(76, 95)
        t.fillcolor('#8C5320')
        t.begin_fill()
        t.circle(13)
        t.end_fill()

    def headFur(self):
        t = self.t
        self.noTrace_goto(0, 68)
        t.seth(0)
        t.fillcolor('#D99B26')
        t.begin_fill()
        t.circle(92)
        t.end_fill()

        tufts = [
            [(-75, 130), (-95, 165), (-55, 150)],
            [(-45, 148), (-55, 185), (-20, 160)],
            [(-10, 155), (0, 190), (18, 155)],
            [(25, 152), (45, 182), (55, 142)],
            [(60, 135), (90, 160), (80, 118)],
            [(-90, 95), (-118, 110), (-92, 65)],
            [(88, 95), (116, 112), (90, 65)]
        ]
        for pts in tufts:
            self.draw_poly(pts, '#E6B03A')

    def faceMask(self):
        t = self.t
        self.noTrace_goto(0, 82)
        t.seth(0)
        t.fillcolor('#F2C58A')
        t.begin_fill()
        t.circle(68)
        t.end_fill()

        self.noTrace_goto(0, 45)
        t.fillcolor('#F7D3A3')
        t.begin_fill()
        t.circle(48)
        t.end_fill()

        self.noTrace_goto(-48, 56)
        t.fillcolor('#E0A96D')
        t.begin_fill()
        t.circle(18)
        t.end_fill()

        self.noTrace_goto(48, 56)
        t.fillcolor('#E0A96D')
        t.begin_fill()
        t.circle(18)
        t.end_fill()

    def crown(self):
        t = self.t
        self.noTrace_goto(-82, 142)
        t.pencolor('#7A4B00')
        t.fillcolor('#FFD700')
        t.begin_fill()
        t.seth(15)
        t.fd(164)
        t.right(100)
        t.fd(22)
        t.seth(195)
        t.fd(164)
        t.left(100)
        t.fd(22)
        t.end_fill()

        self.noTrace_goto(-24, 150)
        t.fillcolor('#D4AF37')
        t.begin_fill()
        t.seth(90)
        t.fd(24)
        t.right(45)
        t.fd(16)
        t.right(90)
        t.fd(16)
        t.right(135)
        t.fd(24)
        t.right(135)
        t.fd(16)
        t.right(90)
        t.fd(16)
        t.end_fill()

        self.noTrace_goto(0, 162)
        t.fillcolor('#C62828')
        t.begin_fill()
        t.circle(7)
        t.end_fill()
        t.pencolor('#000000')

    def leftEye(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(14)
        t.end_fill()

        self.noTrace_goto(x + 4, y + 4)
        t.fillcolor('#5C3317')
        t.begin_fill()
        t.circle(8)
        t.end_fill()

        self.noTrace_goto(x + 2, y + 2)
        t.fillcolor('#000000')
        t.begin_fill()
        t.circle(4)
        t.end_fill()

        self.noTrace_goto(x + 8, y + 10)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(3)
        t.end_fill()

    def rightEye(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(14)
        t.end_fill()

        self.noTrace_goto(x - 4, y + 4)
        t.fillcolor('#5C3317')
        t.begin_fill()
        t.circle(8)
        t.end_fill()

        self.noTrace_goto(x - 2, y + 2)
        t.fillcolor('#000000')
        t.begin_fill()
        t.circle(4)
        t.end_fill()

        self.noTrace_goto(x - 8, y + 10)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(3)
        t.end_fill()

    def brows(self):
        self.draw_poly([(-62, 118), (-8, 98), (-12, 90), (-66, 108)], '#6B3A12')
        self.draw_poly([(62, 118), (8, 98), (12, 90), (66, 108)], '#6B3A12')

    def nose(self):
        t = self.t
        self.noTrace_goto(0, 78)
        t.fillcolor('#D9945A')
        t.begin_fill()
        t.circle(10)
        t.end_fill()

        self.noTrace_goto(-7, 68)
        t.fillcolor('#4A2508')
        t.begin_fill()
        t.circle(4)
        t.end_fill()

        self.noTrace_goto(11, 68)
        t.fillcolor('#4A2508')
        t.begin_fill()
        t.circle(4)
        t.end_fill()

    def mouth(self):
        t = self.t
        self.noTrace_goto(-42, 52)
        t.seth(-15)
        t.fillcolor('#6E0D0D')
        t.begin_fill()
        t.circle(43, 150)
        t.left(150)
        t.circle(-60, 40)
        t.end_fill()

        self.noTrace_goto(-34, 47)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.seth(-10)
        t.circle(35, 140)
        t.right(140)
        t.circle(-18, 135)
        t.end_fill()

        self.draw_poly([(-26, 44), (-20, 24), (-14, 42)], '#FFFFFF')
        self.draw_poly([(26, 44), (20, 24), (14, 42)], '#FFFFFF')

        self.noTrace_goto(-38, 46)
        t.seth(-15)
        t.circle(40, 150)

    def armor(self):
        t = self.t
        self.noTrace_goto(-145, -5)
        t.fillcolor('#8E0000')
        t.begin_fill()
        t.seth(0)
        t.circle(58)
        t.end_fill()

        self.noTrace_goto(-140, -10)
        t.fillcolor('#D4AF37')
        t.begin_fill()
        t.circle(44)
        t.end_fill()

        self.noTrace_goto(-132, -2)
        t.fillcolor('#B71C1C')
        t.begin_fill()
        t.circle(30)
        t.end_fill()

        self.noTrace_goto(30, -5)
        t.fillcolor('#8E0000')
        t.begin_fill()
        t.seth(0)
        t.circle(58)
        t.end_fill()

        self.noTrace_goto(54, -10)
        t.fillcolor('#D4AF37')
        t.begin_fill()
        t.circle(44)
        t.end_fill()

        self.noTrace_goto(66, -2)
        t.fillcolor('#B71C1C')
        t.begin_fill()
        t.circle(30)
        t.end_fill()

        self.noTrace_goto(-95, -220)
        t.fillcolor('#7F0000')
        t.begin_fill()
        t.seth(90)
        t.fd(190)
        t.seth(0)
        t.fd(190)
        t.seth(270)
        t.fd(190)
        t.seth(180)
        t.fd(190)
        t.end_fill()

        self.noTrace_goto(-85, -25)
        t.fillcolor('#FFD700')
        t.begin_fill()
        t.seth(90)
        t.fd(20)
        t.seth(0)
        t.fd(170)
        t.seth(270)
        t.fd(20)
        t.seth(180)
        t.fd(170)
        t.end_fill()

        self.noTrace_goto(0, -55)
        t.fillcolor('#D4AF37')
        t.begin_fill()
        t.circle(24)
        t.end_fill()

        self.noTrace_goto(0, -50)
        t.fillcolor('#4A2508')
        t.begin_fill()
        t.circle(13)
        t.end_fill()

    def staff(self):
        t = self.t
        self.noTrace_goto(-260, -75)
        t.pencolor('#5C3A00')
        t.fillcolor('#D4AF37')
        t.begin_fill()
        t.seth(6)
        t.fd(520)
        t.right(90)
        t.fd(24)
        t.right(90)
        t.fd(520)
        t.right(90)
        t.fd(24)
        t.end_fill()

        self.draw_poly([(-260, -75), (-225, -72), (-225, -48), (-260, -51)], '#B71C1C')
        self.draw_poly([(225, -68), (260, -65), (260, -41), (225, -44)], '#B71C1C')

        for bx in (-180, -110, 110, 180):
            by = -73 + (bx + 260) * 0.105
            self.noTrace_goto(bx, by)
            t.seth(96)
            t.fd(24)

        t.pencolor('#000000')

    def hands(self):
        t = self.t
        self.noTrace_goto(-88, -95)
        t.fillcolor('#C88A3B')
        t.begin_fill()
        t.circle(26)
        t.end_fill()

        self.noTrace_goto(-88, -75)
        t.fillcolor('#E0A96D')
        t.begin_fill()
        t.circle(18)
        t.end_fill()

        self.noTrace_goto(62, -90)
        t.fillcolor('#C88A3B')
        t.begin_fill()
        t.circle(26)
        t.end_fill()

        self.noTrace_goto(62, -70)
        t.fillcolor('#E0A96D')
        t.begin_fill()
        t.circle(18)
        t.end_fill()

    def body(self):
        self.cape()
        self.feathers()
        self.ears()
        self.headFur()
        self.faceMask()
        self.crown()
        self.brows()
        self.leftEye(-36, 92)
        self.rightEye(36, 92)
        self.nose()
        self.mouth()
        self.armor()
        self.staff()
        self.hands()
        self.t.hideturtle()

    def start(self):
        self.body()


def main():
    print('Painting The Monkey King... ')
    turtle.screensize(800, 600)
    turtle.title('The Monkey King')
    monkey = MonkeyKing()
    monkey.start()
    turtle.mainloop()


if __name__ == '__main__':
    main()
```

---

# 5. ⚡ Pikachu Turtle Drawing (`draw-pikachu.py`)

## 5A. Original Version
```python
#! /usr/bin/env python3
# -*- coding: utf-8 -*-

import turtle

def getPosition(x, y):
    turtle.setx(x)
    turtle.sety(y)
    print(x, y)

class Pikachu:

    def __init__(self):
        self.t = turtle.Turtle()
        t = self.t
        t.pensize(3)
        t.speed(9)
        t.ondrag(getPosition)

    def noTrace_goto(self, x, y):
        self.t.penup()
        self.t.goto(x, y)
        self.t.pendown()

    def leftEye(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#333333')
        t.begin_fill()
        t.circle(22)
        t.end_fill()

        self.noTrace_goto(x, y+10)
        t.fillcolor('#000000')
        t.begin_fill()
        t.circle(10)
        t.end_fill()

        self.noTrace_goto(x+6, y + 22)
        t.fillcolor('#ffffff')
        t.begin_fill()
        t.circle(10)
        t.end_fill()

    def rightEye(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#333333')
        t.begin_fill()
        t.circle(22)
        t.end_fill()

        self.noTrace_goto(x, y+10)
        t.fillcolor('#000000')
        t.begin_fill()
        t.circle(10)
        t.end_fill()

        self.noTrace_goto(x-6, y + 22)
        t.fillcolor('#ffffff')
        t.begin_fill()
        t.circle(10)
        t.end_fill()

    def mouth(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t

        t.fillcolor('#88141D')
        t.begin_fill()
        l1 = []
        l2 = []
        t.seth(190)
        a = 0.7
        for i in range(28):
            a += 0.1
            t.right(3)
            t.fd(a)
            l1.append(t.position())

        self.noTrace_goto(x, y)

        t.seth(10)
        a = 0.7
        for i in range(28):
            a += 0.1
            t.left(3)
            t.fd(a)
            l2.append(t.position())

        t.seth(10)
        t.circle(50, 15)
        t.left(180)
        t.circle(-50, 15)

        t.circle(-50, 40)
        t.seth(233)
        t.circle(-50, 55)
        t.left(180)
        t.circle(50, 12.1)
        t.end_fill()

        self.noTrace_goto(17, 54)
        t.fillcolor('#DD716F')
        t.begin_fill()
        t.seth(145)
        t.circle(40, 86)
        t.penup()
        for pos in reversed(l1[:20]):
            t.goto(pos[0], pos[1]+1.5)
        for pos in l2[:20]:
            t.goto(pos[0], pos[1]+1.5)
        t.pendown()
        t.end_fill()

        self.noTrace_goto(-17, 94)
        t.seth(8)
        t.fd(4)
        t.back(8)

    def leftCheek(self, x, y):
        turtle.tracer(False)
        t = self.t
        self.noTrace_goto(x, y)
        t.seth(300)
        t.fillcolor('#DD4D28')
        t.begin_fill()
        a = 2.3
        for i in range(120):
            if 0 <= i < 30 or 60 <= i < 90:
                a -= 0.05
                t.lt(3)
                t.fd(a)
            else:
                a += 0.05
                t.lt(3)
                t.fd(a)
        t.end_fill()
        turtle.tracer(True)

    def rightCheek(self, x, y):
        t = self.t
        turtle.tracer(False)
        self.noTrace_goto(x, y)
        t.seth(60)
        t.fillcolor('#DD4D28')
        t.begin_fill()
        a = 2.3
        for i in range(120):
            if 0 <= i < 30 or 60 <= i < 90:
                a -= 0.05
                t.lt(3)
                t.fd(a)
            else:
                a += 0.05
                t.lt(3)
                t.fd(a)
        t.end_fill()
        turtle.tracer(True)

    def colorLeftEar(self, x, y):
        t = self.t
        self.noTrace_goto(x, y)
        t.fillcolor('#000000')
        t.begin_fill()
        t.seth(330)
        t.circle(100, 35)
        t.seth(219)
        t.circle(-300, 19)
        t.seth(110)
        t.circle(-30, 50)
        t.circle(-300, 10)
        t.end_fill()

    def colorRightEar(self, x, y):
        t = self.t
        self.noTrace_goto(x, y)
        t.fillcolor('#000000')
        t.begin_fill()
        t.seth(300)
        t.circle(-100, 30)
        t.seth(35)
        t.circle(300, 15)
        t.circle(30, 50)
        t.seth(190)
        t.circle(300, 17)
        t.end_fill()

    def body(self):
        t = self.t

        t.fillcolor('#F6D02F')
        t.begin_fill()
        t.penup()
        t.circle(130, 40)
        t.pendown()
        t.circle(100, 105)
        t.left(180)
        t.circle(-100, 5)

        t.seth(20)
        t.circle(300, 30)
        t.circle(30, 50)
        t.seth(190)
        t.circle(300, 36)

        t.seth(150)
        t.circle(150, 70)

        t.seth(200)
        t.circle(300, 40)
        t.circle(30, 50)
        t.seth(20)
        t.circle(300, 35)

        t.seth(240)
        t.circle(105, 95)
        t.left(180)
        t.circle(-105, 5)

        t.seth(210)
        t.circle(500, 18)
        t.seth(200)
        t.fd(10)
        t.seth(280)
        t.fd(7)
        t.seth(210)
        t.fd(10)
        t.seth(300)
        t.circle(10, 80)
        t.seth(220)
        t.fd(10)
        t.seth(300)
        t.circle(10, 80)
        t.seth(240)
        t.fd(12)
        t.seth(0)
        t.fd(13)
        t.seth(240)
        t.circle(10, 70)
        t.seth(10)
        t.circle(10, 70)
        t.seth(10)
        t.circle(300, 18)

        t.seth(75)
        t.circle(500, 8)
        t.left(180)
        t.circle(-500, 15)
        t.seth(250)
        t.circle(100, 65)

        t.seth(320)
        t.circle(100, 5)
        t.left(180)
        t.circle(-100, 5)
        t.seth(220)
        t.circle(200, 20)
        t.circle(20, 70)

        t.seth(60)
        t.circle(-100, 20)
        t.left(180)
        t.circle(100, 20)
        t.seth(300)
        t.circle(10, 70)

        t.seth(60)
        t.circle(-100, 20)
        t.left(180)
        t.circle(100, 20)
        t.seth(10)
        t.circle(100, 60)

        t.seth(180)
        t.circle(-100, 10)
        t.left(180)
        t.circle(100, 10)
        t.seth(5)
        t.circle(100, 10)
        t.circle(-100, 40)
        t.circle(100, 35)
        t.left(180)
        t.circle(-100, 10)

        t.seth(290)
        t.circle(100, 55)
        t.circle(10, 50)

        t.seth(120)
        t.circle(100, 20)
        t.left(180)
        t.circle(-100, 20)

        t.seth(0)
        t.circle(10, 50)

        t.seth(110)
        t.circle(100, 20)
        t.left(180)
        t.circle(-100, 20)

        t.seth(30)
        t.circle(20, 50)

        t.seth(100)
        t.circle(100, 40)

        t.seth(200)
        t.circle(-100, 5)
        t.left(180)
        t.circle(100, 5)
        t.left(30)
        t.circle(100, 75)
        t.right(15)
        t.circle(-300, 21)
        t.left(180)
        t.circle(300, 3)

        t.seth(43)
        t.circle(200, 60)

        t.right(10)
        t.fd(10)

        t.circle(5, 160)
        t.seth(90)
        t.circle(5, 160)
        t.seth(90)

        t.fd(10)
        t.seth(90)
        t.circle(5, 180)
        t.fd(10)

        t.left(180)
        t.left(20)
        t.fd(10)
        t.circle(5, 170)
        t.fd(10)
        t.seth(240)
        t.circle(50, 30)

        t.end_fill()
        self.noTrace_goto(130, 125)
        t.seth(-20)
        t.fd(5)
        t.circle(-5, 160)
        t.fd(5)

        self.noTrace_goto(166, 130)
        t.seth(-90)
        t.fd(3)
        t.circle(-4, 180)
        t.fd(3)
        t.seth(-90)
        t.fd(3)
        t.circle(-4, 180)
        t.fd(3)

        self.noTrace_goto(168, 134)
        t.fillcolor('#F6D02F')
        t.begin_fill()
        t.seth(40)
        t.fd(200)
        t.seth(-80)
        t.fd(150)
        t.seth(210)
        t.fd(150)
        t.left(90)
        t.fd(100)
        t.right(95)
        t.fd(100)
        t.left(110)
        t.fd(70)
        t.right(110)
        t.fd(80)
        t.left(110)
        t.fd(30)
        t.right(110)
        t.fd(32)

        t.right(106)
        t.circle(100, 25)
        t.right(15)
        t.circle(-300, 2)

        t.seth(30)
        t.fd(40)
        t.left(100)
        t.fd(70)
        t.right(100)
        t.fd(80)
        t.left(100)
        t.fd(46)
        t.seth(66)
        t.circle(200, 38)
        t.right(10)
        t.fd(10)
        t.end_fill()

        t.fillcolor('#923E24')
        self.noTrace_goto(126.82, -156.84)
        t.begin_fill()

        t.seth(30)
        t.fd(40)
        t.left(100)
        t.fd(40)
        t.pencolor('#923e24')
        t.seth(-30)
        t.fd(30)
        t.left(140)
        t.fd(20)
        t.right(150)
        t.fd(20)
        t.left(150)
        t.fd(20)
        t.right(150)
        t.fd(20)
        t.left(130)
        t.fd(18)
        t.pencolor('#000000')
        t.seth(-45)
        t.fd(67)
        t.right(110)
        t.fd(80)
        t.left(110)
        t.fd(30)
        t.right(110)
        t.fd(32)
        t.right(106)
        t.circle(100, 25)
        t.right(15)
        t.circle(-300, 2)
        t.end_fill()

        self.cap(-134.07, 147.81)
        self.mouth(-5, 25)
        self.leftCheek(-126, 32)
        self.rightCheek(107, 63)
        self.colorLeftEar(-250, 100)
        self.colorRightEar(140, 270)
        self.leftEye(-85, 90)
        self.rightEye(50, 110)
        t.hideturtle()

    def cap(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.fillcolor('#CD0000')
        t.begin_fill()
        t.seth(200)
        t.circle(400, 7)
        t.left(180)
        t.circle(-400, 30)
        t.circle(30, 60)
        t.fd(50)
        t.circle(30, 45)
        t.fd(60)
        t.left(5)
        t.circle(30, 70)
        t.right(20)
        t.circle(200, 70)
        t.circle(30, 60)
        t.fd(70)
        t.right(35)
        t.fd(50)
        t.circle(8, 100)
        t.end_fill()
        self.noTrace_goto(-168.47, 185.52)
        t.seth(36)
        t.circle(-270, 54)
        t.left(180)
        t.circle(270, 27)
        t.circle(-80, 98)

        t.fillcolor('#444444')
        t.begin_fill()
        t.left(180)
        t.circle(80, 197)
        t.left(58)
        t.circle(200, 45)
        t.end_fill()

        self.noTrace_goto(-58, 270)
        t.pencolor('#228B22')
        t.dot(35)

        self.noTrace_goto(-30, 280)
        t.fillcolor('#228B22')
        t.begin_fill()
        t.seth(100)
        t.circle(30, 180)
        t.seth(190)
        t.fd(15)
        t.seth(100)
        t.circle(-45, 180)
        t.right(90)
        t.fd(15)
        t.end_fill()
        t.pencolor('#000000')

    def start(self):
        self.body()

def main():
    print('Painting the Pikachu... ')
    turtle.screensize(800, 600)
    turtle.title('Pikachu')
    pikachu = Pikachu()
    pikachu.start()
    turtle.mainloop()

if __name__ == '__main__':
    main()
```

## 5B. Ice-Blue Pikachu Color Map
To recolor the original Pikachu into the **Ice-Blue Variant**, replace these hex colors:
- Body & Tail (`#F6D02F`) \(\rightarrow\) `#4FC3F7`
- Tail Stripe (`#923E24`) \(\rightarrow\) `#1565C0`
- Cheeks (`#DD4D28`) \(\rightarrow\) `#FF80AB`
- Tongue (`#DD716F`) \(\rightarrow\) `#F48FB1`
- Cap (`#CD0000`) \(\rightarrow\) `#7B1FA2`
- Cap Accent (`#228B22`) \(\rightarrow\) `#FFC107`
- Eye Rim (`#333333`) \(\rightarrow\) `#1B3B6F`

---

# 6. 🌰 Totoro Turtle Drawing (`totoro.py`)

```python
#! /usr/bin/env python3
# -*- coding: utf-8 -*-

import turtle
import math

class Totoro:

    def __init__(self):
        self.t = turtle.Turtle()
        self.t.hideturtle()
        self.t.speed(0)
        turtle.tracer(4)
        turtle.bgcolor('#E8F4F8')

    def goto_xy(self, x, y):
        self.t.penup()
        self.t.goto(x, y)
        self.t.pendown()

    def draw_oval(self, cx, cy, rx, ry, color, tilt_deg=0, steps=120):
        t = self.t
        tilt = math.radians(tilt_deg)
        points = []
        for i in range(steps + 1):
            angle = 2 * math.pi * i / steps
            x = rx * math.cos(angle)
            y = ry * math.sin(angle)
            xr = x * math.cos(tilt) - y * math.sin(tilt)
            yr = x * math.sin(tilt) + y * math.cos(tilt)
            points.append((cx + xr, cy + yr))

        t.fillcolor(color)
        self.goto_xy(points[0][0], points[0][1])
        t.begin_fill()
        for px, py in points[1:]:
            t.goto(px, py)
        t.end_fill()

    def draw_polygon(self, points, color):
        t = self.t
        t.fillcolor(color)
        self.goto_xy(points[0][0], points[0][1])
        t.begin_fill()
        for px, py in points[1:]:
            t.goto(px, py)
        t.goto(points[0][0], points[0][1])
        t.end_fill()

    def draw_line(self, x1, y1, x2, y2, color, width=3):
        t = self.t
        t.pencolor(color)
        t.pensize(width)
        self.goto_xy(x1, y1)
        t.goto(x2, y2)

    def draw_ears(self):
        self.draw_polygon([(-95, 85), (-70, 155), (-40, 95)], '#6E7B7B')
        self.draw_polygon([(-82, 95), (-70, 138), (-52, 98)], '#4A5454')
        self.draw_polygon([(95, 85), (70, 155), (40, 95)], '#6E7B7B')
        self.draw_polygon([(82, 95), (70, 138), (52, 98)], '#4A5454')

    def draw_body(self):
        self.draw_oval(0, 25, 112, 92, '#6E7B7B')
        self.draw_oval(0, -75, 132, 125, '#6E7B7B')
        self.draw_oval(0, -35, 120, 75, '#6E7B7B')
        self.draw_oval(0, -65, 82, 98, '#F3E5AB')

        for row in range(3):
            y_top = -15 - row * 42
            y_bottom = y_top - 24
            half_w = 28 - row * 3
            self.draw_polygon(
                [(-half_w, y_top), (0, y_bottom), (half_w, y_top),
                 (half_w - 8, y_top), (0, y_bottom + 10), (-half_w + 8, y_top)],
                '#6E7B7B'
            )

    def draw_arms(self):
        self.draw_oval(-122, -20, 24, 42, '#6E7B7B', tilt_deg=25)
        self.draw_oval(122, -20, 24, 42, '#6E7B7B', tilt_deg=-25)

    def draw_feet(self):
        self.draw_oval(-55, -190, 42, 20, '#6E7B7B')
        for dx in (-18, 0, 18):
            self.draw_line(-55 + dx, -198, -55 + dx, -182, '#3B4242', width=3)

        self.draw_oval(55, -190, 42, 20, '#6E7B7B')
        for dx in (-18, 0, 18):
            self.draw_line(55 + dx, -198, 55 + dx, -182, '#3B4242', width=3)

    def draw_face(self):
        self.draw_oval(-42, 48, 17, 17, '#FFFFFF')
        self.draw_oval(-40, 48, 6, 6, '#1A1A1A')
        self.draw_oval(42, 48, 17, 17, '#FFFFFF')
        self.draw_oval(40, 48, 6, 6, '#1A1A1A')
        self.draw_polygon([(-10, 22), (10, 22), (0, 12)], '#2B2B2B')

        self.draw_line(-82, 22, -135, 32, '#2B2B2B', width=3)
        self.draw_line(-84, 12, -140, 10, '#2B2B2B', width=3)
        self.draw_line(-82, 2, -135, -12, '#2B2B2B', width=3)
        self.draw_line(82, 22, 135, 32, '#2B2B2B', width=3)
        self.draw_line(84, 12, 140, 10, '#2B2B2B', width=3)
        self.draw_line(82, 2, 135, -12, '#2B2B2B', width=3)

    def draw_leaf(self):
        self.draw_line(0, 110, 0, 135, '#2E6B34', width=5)
        self.draw_oval(28, 150, 46, 16, '#3CB371', tilt_deg=25)
        self.draw_line(-8, 134, 62, 162, '#226B3A', width=2)

    def start(self):
        self.draw_ears()
        self.draw_arms()
        self.draw_feet()
        self.draw_body()
        self.draw_face()
        self.draw_leaf()
        turtle.update()

def main():
    print('Painting Totoro...')
    turtle.setup(800, 600)
    turtle.title('Totoro')
    totoro = Totoro()
    totoro.start()
    turtle.mainloop()

if __name__ == '__main__':
    main()
```

---

# 7. 🐼 Kung Fu Panda Turtle Drawing (`kungfu_panda.py`)

```python
#! /usr/bin/env python3
# -*- coding: utf-8 -*-

import turtle

def getPosition(x, y):
    turtle.setx(x)
    turtle.sety(y)
    print(x, y)

class KungFuPanda:

    def __init__(self):
        self.t = turtle.Turtle()
        t = self.t
        t.pensize(3)
        t.speed(9)
        t.ondrag(getPosition)

    def noTrace_goto(self, x, y):
        self.t.penup()
        self.t.goto(x, y)
        self.t.pendown()

    def leftEar(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(34)
        t.end_fill()

    def rightEar(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(34)
        t.end_fill()

    def leftArm(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(38)
        t.end_fill()

    def rightArm(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(38)
        t.end_fill()

    def leftFoot(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(32)
        t.end_fill()

        self.noTrace_goto(x + 14, y + 22)
        t.fillcolor('#8B7355')
        t.begin_fill()
        t.circle(12)
        t.end_fill()

    def rightFoot(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(32)
        t.end_fill()

        self.noTrace_goto(x + 14, y + 22)
        t.fillcolor('#8B7355')
        t.begin_fill()
        t.circle(12)
        t.end_fill()

    def torsoBase(self):
        t = self.t
        self.noTrace_goto(0, -73)
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(108)
        t.end_fill()

    def belly(self):
        t = self.t
        self.noTrace_goto(0, -81)
        t.seth(0)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(76)
        t.end_fill()

    def head(self):
        t = self.t
        self.noTrace_goto(0, 10)
        t.seth(0)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(88)
        t.end_fill()

    def shorts(self):
        t = self.t
        self.noTrace_goto(-105, -30)
        t.seth(270)
        t.fillcolor('#8B5A2B')
        t.begin_fill()
        t.fd(50)
        t.circle(105, 180)
        t.fd(50)
        t.goto(-105, -30)
        t.end_fill()

        self.noTrace_goto(-105, -78)
        t.pencolor('#F1C40F')
        t.seth(0)
        t.circle(105, 12)
        self.noTrace_goto(-105, -78)
        t.seth(180)
        t.circle(-105, 12)
        t.pencolor('#000000')

    def sash(self):
        t = self.t
        self.noTrace_goto(-112, -35)
        t.seth(90)
        t.fillcolor('#C0392B')
        t.begin_fill()
        t.fd(25)
        t.seth(0)
        t.fd(224)
        t.seth(270)
        t.fd(25)
        t.seth(180)
        t.fd(224)
        t.end_fill()

        self.noTrace_goto(-112, -35)
        t.pencolor('#F1C40F')
        t.seth(0)
        t.fd(224)
        self.noTrace_goto(-112, -10)
        t.seth(0)
        t.fd(224)

        self.noTrace_goto(108, -25)
        t.pencolor('#000000')
        t.fillcolor('#C0392B')
        t.begin_fill()
        t.seth(-70)
        t.fd(55)
        t.left(120)
        t.fd(18)
        t.right(140)
        t.fd(50)
        t.end_fill()

    def drawPatch(self, x, y, start_angle):
        t = self.t
        self.noTrace_goto(x, y)
        t.seth(start_angle)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        a = 1.6
        for i in range(120):
            if 0 <= i < 30 or 60 <= i < 90:
                a -= 0.04
                t.lt(3)
                t.fd(a)
            else:
                a += 0.04
                t.lt(3)
                t.fd(a)
        t.end_fill()

    def leftEye(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(13)
        t.end_fill()

        self.noTrace_goto(x + 3, y + 6)
        t.fillcolor('#3B2314')
        t.begin_fill()
        t.circle(7)
        t.end_fill()

        self.noTrace_goto(x + 6, y + 13)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(3)
        t.end_fill()

    def rightEye(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(13)
        t.end_fill()

        self.noTrace_goto(x - 3, y + 6)
        t.fillcolor('#3B2314')
        t.begin_fill()
        t.circle(7)
        t.end_fill()

        self.noTrace_goto(x - 6, y + 13)
        t.fillcolor('#FFFFFF')
        t.begin_fill()
        t.circle(3)
        t.end_fill()

    def nose(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.seth(0)
        t.fillcolor('#1C1C1C')
        t.begin_fill()
        t.circle(10)
        t.end_fill()

        self.noTrace_goto(x + 4, y + 12)
        t.fillcolor('#555555')
        t.begin_fill()
        t.circle(3)
        t.end_fill()

    def mouth(self, x, y):
        self.noTrace_goto(x, y)
        t = self.t
        t.pensize(3)
        t.seth(-60)
        t.circle(28, 120)

    def body(self):
        t = self.t
        self.leftEar(-72, 131)
        self.rightEar(72, 131)
        self.leftArm(-135, -58)
        self.rightArm(135, -58)
        self.leftFoot(-65, -222)
        self.rightFoot(65, -222)
        self.torsoBase()
        self.belly()
        self.head()
        self.shorts()
        self.sash()
        self.drawPatch(-48, 102, 300)
        self.drawPatch(48, 102, 60)
        self.leftEye(-40, 92)
        self.rightEye(40, 92)
        self.nose(-10, 72)
        self.mouth(-28, 66)
        t.hideturtle()

    def start(self):
        self.body()

def main():
    print('Painting the Kung Fu Panda... ')
    turtle.screensize(800, 600)
    turtle.title('Kung Fu Panda')
    panda = KungFuPanda()
    panda.start()
    turtle.mainloop()

if __name__ == '__main__':
    main()
```

---

# 8. 🎬 Bonus Reference: *The Untamed* (2019) Streaming (Hindi)

Finding a **100% free and ad-free** legal stream is not possible; official free tiers are ad-supported.

| Platform | Language | Cost | Notes |
| :--- | :--- | :--- | :--- |
| **MX Player** | Hindi Dubbed | Free | Official free ad-supported option |
| **WeTV** | Hindi Subtitles | Free / VIP | Ad-free requires VIP |
| **Airtel Xstream Play** | Hindi Dubbed | Free (verify) | May require account/phone verification |
| **YouTube** | Hindi Dubbed | Free | Fan-uploaded channels; availability varies |

> Avoid unofficial pirate sites/Telegram links claiming "free full HD no ads" due to malware and pop-up risks.

---

## 🛠️ Troubleshooting

1. **`MovieWriter imagemagick unavailable; using Pillow instead.`**
   - Replace `writer='imagemagick'` with `writer='pillow'`.
2. **`ComplexWarning: Casting complex values to real discards the imaginary part`**
   - Clamp `3.3 - xi**2` with `max(0.0, 3.3 - xi**2)` and use `np.real(yi)`.
3. **`ValueError: The truth value of an array...`**
   - Tag shape tuples explicitly (`('ellipse', ...)` vs `('poly', ...)`) instead of comparing an array to a string.
4. **High CPU usage in `heart watch.py`**
   - Increase `FRAME_DELAY` from `0.05` to `0.08` or lower `WAVE_SAMPLES` from `1600` to `800`.

---

## 📄 License
Free to use, modify, and share for personal or educational projects.
