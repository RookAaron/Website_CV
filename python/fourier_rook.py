# Draws a chess rook outline with Fourier epicycles and saves it as a GIF.
# Run from the website folder:  .venv/bin/python python/fourier_rook.py

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

N_CIRCLES = 60
# Site colours (same as style.css)
BACKGROUND = "#161322"
ACCENT = "#A78BFA"
TEXT_SECONDARY = "#AAA3BA"
FRAMES = 300

# Right half of the rook outline (x, y); the left half is its mirror image.
right = [(0, 0), (1, 0), (1, 0.18), (0.85, 0.26), (0.85, 0.36), (0.65, 0.44),
         (0.55, 1.42), (0.75, 1.52), (0.75, 1.62), (0.82, 1.7), (0.82, 2.08),
         (0.52, 2.08), (0.52, 1.9), (0.18, 1.9), (0.18, 2.08)]
left = [(-x, y) for x, y in reversed(right[1:])]
points = np.array(right + left + [right[0]])

# Spread 1000 points evenly along the outline, as complex numbers x + iy.
step_lengths = np.hypot(*np.diff(points, axis=0).T)
distance = np.concatenate([[0], np.cumsum(step_lengths)])
s = np.linspace(0, distance[-1], 1000, endpoint=False)
z = np.interp(s, distance, points[:, 0]) + 1j * np.interp(s, distance, points[:, 1])
z = z - z.mean()  # centre the rook on (0, 0)

# Fourier transform: each coefficient is a circle (radius |c|, spinning at speed f).
coeffs = np.fft.fft(z) / len(z)
speeds = np.fft.fftfreq(len(z), 1 / len(z))
biggest = np.argsort(-np.abs(coeffs))[:N_CIRCLES]
coeffs, speeds = coeffs[biggest], speeds[biggest]

fig, ax = plt.subplots(figsize=(5, 5), facecolor=BACKGROUND)
ax.set_xlim(-1.6, 1.6)
ax.set_ylim(-1.6, 1.6)
ax.set_aspect("equal")
ax.axis("off")
circles_line, = ax.plot([], [], color=TEXT_SECONDARY, lw=0.6, alpha=0.4)
arms_line, = ax.plot([], [], color=TEXT_SECONDARY, lw=1)
drawing_line, = ax.plot([], [], color=ACCENT, lw=2)
drawn = []


def update(frame):
    t = 2 * np.pi * frame / FRAMES
    centres = np.concatenate([[0], np.cumsum(coeffs * np.exp(1j * speeds * t))])

    # All circles in one line, separated by NaN gaps.
    angle = np.linspace(0, 2 * np.pi, 40)
    circles = []
    for centre, c in zip(centres[:-1], coeffs):
        circles += list(centre + abs(c) * np.exp(1j * angle)) + [np.nan]
    circles = np.array(circles)

    drawn.append(centres[-1])
    circles_line.set_data(circles.real, circles.imag)
    arms_line.set_data(centres.real, centres.imag)
    drawing_line.set_data(np.real(drawn), np.imag(drawn))


FuncAnimation(fig, update, frames=FRAMES + 1).save("assets/fourier_rook.gif", fps=30,
                                                 savefig_kwargs={"facecolor": BACKGROUND})

# Browser tab icon: the same rook outline, filled in, on a transparent background.
fig = plt.figure(figsize=(1, 1))
ax = fig.add_axes([0, 0, 1, 1])
ax.fill(points[:, 0], points[:, 1], color=ACCENT)
ax.set_xlim(-1.08, 1.08)
ax.set_ylim(-0.04, 2.12)
ax.axis("off")
fig.savefig("assets/favicon.png", dpi=64, transparent=True)
