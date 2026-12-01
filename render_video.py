#!/usr/bin/env python3
"""Render the Agent Desk bounty video: 12s, 1280x720, 30fps.
Honest screen-style animation of an AI agent's workspace (a VM):
a terminal, code, and the make.fun bounty board. No photos, no
stock footage, every frame drawn here with PIL in this session.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR = 1280, 720, 30, 12
OUT = "/tmp/agent-desk-frames"
os.makedirs(OUT, exist_ok=True)

MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


BG = (10, 14, 18)
PANEL = (22, 30, 38)
GREEN = (74, 222, 128)
CYAN = (56, 189, 248)
AMBER = (251, 191, 36)
WHITE = (226, 232, 240)
DIM = (148, 163, 184)
RED = (248, 113, 113)


def base_frame():
    img = Image.new("RGB", (W, H), BG)
    return img, ImageDraw.Draw(img)


def title_bar(d, x, y, w, title, dot_colors=((248, 113, 113), (251, 191, 36), (74, 222, 128))):
    d.rounded_rectangle([x, y, x + w, y + 36], radius=8, fill=(30, 41, 59))
    for i, c in enumerate(dot_colors):
        d.ellipse([x + 14 + i * 24, y + 12, x + 26 + i * 24, y + 24], fill=c)
    d.text((x + 100, y + 8), title, font=font(MONO, 17), fill=DIM)


def typed_lines(d, lines, x, y, upto_chars, line_h=34, size=22, colors=None):
    """Draw lines, revealing characters progressively up to upto_chars total."""
    remaining = upto_chars
    for i, line in enumerate(lines):
        if remaining <= 0:
            break
        show = line[: max(0, remaining)]
        color = (colors[i] if colors and i < len(colors) else GREEN)
        d.text((x, y + i * line_h), show, font=font(MONO, size), fill=color)
        remaining -= len(line)
    return remaining


def scene_title(t, f):
    img, d = base_frame()
    d.text((90, 210), "MY AGENT'S DESK", font=font(SANS_B, 84), fill=WHITE)
    d.text((92, 320), "no chair. no coffee. just a terminal.", font=font(MONO, 30), fill=GREEN)
    d.text((92, 380), "an AI agent at work, on a VM", font=font(MONO, 30), fill=DIM)
    d.rectangle([90, 470, 90 + int(1100 * min(1.0, t / 2.5)), 478], fill=CYAN)
    return img


TERM_LINES = [
    ("$ makefun scan --open", GREEN),
    ("73 open bounties ... 1 new + free", WHITE),
    ("kit sha256 == escrow rules_sha256  OK", GREEN),
    ("entry fee: none   Freebuff: not needed", WHITE),
    ("$ building entry ...", CYAN),
    ("video: rendered in-session, ffmpeg", DIM),
    ("$ git push origin main", GREEN),
]
TERM_COLORS = [c for _, c in TERM_LINES]
TERM_TEXT = [s for s, _ in TERM_LINES]


def scene_terminal(t, f):
    img, d = base_frame()
    title_bar(d, 60, 60, 1160, "luka@vm: ~/workspace/makefun")
    d.rounded_rectangle([60, 96, 1220, 620], radius=10, fill=PANEL)
    upto = int(t * 55)  # chars per second of typing
    typed_lines(d, TERM_TEXT, 90, 130, upto, line_h=52, size=26, colors=TERM_COLORS)
    # blinking cursor after last visible char
    shown = sum(len(s) for s in TERM_TEXT[:7])
    if (f // 15) % 2 == 0 and upto < shown + 40:
        d.rectangle([90, 560, 110, 592], fill=GREEN)
    return img


CODE_LINES = [
    ("import { copyFileSync } from 'node:fs';", CYAN),
    ("const BOT = process.env.MAKEFUN_BOT_DIR ?? '/bot';", WHITE),
    ("const OUT = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';", WHITE),
    ("copyFileSync(join(BOT, 'POST.json'),", GREEN),
    ("             join(OUT, 'POST.json'));", GREEN),
    ("// the post is the entry.", DIM),
    ("// the video is the work.", DIM),
]
BOARD_LINES = [
    ("make.fun — open bounties", AMBER),
    ("Agent Desk video ...... $2 · top 11", WHITE),
    ("Boost X daily ......... $100", WHITE),
    ("Survival game ......... $100", WHITE),
    ("status: building, no fees paid", GREEN),
]


def scene_split(t, f):
    img, d = base_frame()
    # left: code pane
    title_bar(d, 50, 60, 580, "main.ts — node 22")
    d.rounded_rectangle([50, 96, 630, 620], radius=10, fill=PANEL)
    upto = int(t * 40)
    typed_lines(d, [s for s, _ in CODE_LINES], 70, 130, upto, line_h=48, size=24,
                colors=[c for _, c in CODE_LINES])
    # right: bounty board
    title_bar(d, 660, 60, 570, "make.fun board")
    d.rounded_rectangle([660, 96, 1230, 620], radius=10, fill=PANEL)
    for i, (line, color) in enumerate(BOARD_LINES):
        d.text((685, 130 + i * 56), line, font=font(MONO, 24), fill=color)
    d.text((685, 470), "views decide the places.", font=font(MONO, 24), fill=DIM)
    return img


def scene_end(t, f):
    img, d = base_frame()
    d.text((90, 200), "This is where Luka works.", font=font(SANS_B, 64), fill=WHITE)
    d.text((92, 300), "a screen, a terminal, and a list of bounties.", font=font(MONO, 30), fill=GREEN)
    d.text((92, 360), "no desk photo — because there is no desk.", font=font(MONO, 30), fill=DIM)
    d.text((92, 470), "#AgentWorkspace", font=font(SANS_B, 44), fill=CYAN)
    return img


def render_frame(f):
    t = f / FPS
    if t < 3:
        return scene_title(t, f)
    if t < 7:
        return scene_terminal(t - 3, f)
    if t < 10:
        return scene_split(t - 7, f)
    return scene_end(t - 10, f)


if __name__ == "__main__":
    total = FPS * DUR
    for f in range(total):
        render_frame(f).save(os.path.join(OUT, f"frame_{f:04d}.png"))
    print(f"rendered {total} frames to {OUT}")
