"""Buddy's face on top of every window. Drag to move, right-click to close."""
import json
import math
import threading
import time
import tkinter as tk
import urllib.request
from pathlib import Path

ENV = Path(__file__).resolve().parents[1] / "backend" / ".env"
URL = "http://127.0.0.1:8000/api/v1/pet"
CLEAR = "#ff00fe"  # this colour becomes see-through on Windows
W, H = 260, 290

mood = {"state": "off", "bubble": ""}


def read_token() -> str:
    for line in ENV.read_text(encoding="utf-8-sig").splitlines():
        if line.startswith("BUDDY_API_TOKEN="):
            return line.split("=", 1)[1].strip().strip("\"'")
    raise SystemExit("BUDDY_API_TOKEN is missing from backend/.env")


def poll(token: str) -> None:
    request = urllib.request.Request(URL, headers={"X-Buddy-Token": token})
    while True:
        try:
            with urllib.request.urlopen(request, timeout=2) as response:
                mood.update(json.load(response))
        except (OSError, ValueError):
            mood.update(state="off", bubble="")
        time.sleep(0.4)


def draw() -> None:
    now, state = time.time(), mood["state"]
    canvas.delete("all")
    speed = 9 if state == "thinking" else 2.5
    y = 170 + math.sin(now * speed) * 6  # gentle bouncing

    def oval(x1, y1, x2, y2, fill):
        canvas.create_oval(x1, y + y1, x2, y + y2, fill=fill, outline="")

    for x in (105, 138):  # feet
        oval(x, 82, x + 20, 100, "#7357e8")
    oval(70, -15, 190, 92, "#9d82ff")  # head
    oval(80, 2, 180, 86, "#ffe3d3")  # face
    for points in ((150, -12, 120, -30, 122, 4), (150, -12, 180, -30, 178, 4)):  # bow
        canvas.create_polygon(
            [v + (y if i % 2 else 0) for i, v in enumerate(points)], fill="#ff6fae"
        )
    oval(142, -20, 158, -4, "#ff4d97")
    closed = state in ("off", "sleeping") or now % 4 < 0.15
    for x in (100, 140):  # eyes
        if closed:
            canvas.create_line(x, y + 40, x + 10, y + 45, x + 20, y + 40,
                               smooth=True, width=3, fill="#2b2250")
        else:
            oval(x, 26, x + 20, 54, "#2b2250")
            oval(x + 4, 30, x + 12, 39, "white")
    for x in (86, 156):  # blush
        oval(x, 55, x + 18, 65, "#ff9ec7")
    opening = 6 + abs(math.sin(now * 12)) * 12 if state == "speaking" else 7
    oval(122, 59, 138, 59 + opening, "#c2386b")
    if state == "listening":
        canvas.create_oval(64, y - 21, 196, y + 98, outline="#2ee6b8", width=4)

    text = mood["bubble"]
    if text:
        text = text if len(text) <= 160 else text[:157] + "..."
        label = canvas.create_text(W / 2, 112, text=text, width=W - 40, anchor="s",
                                   font=("Segoe UI", 10), fill="#222")
        x1, y1, x2, y2 = canvas.bbox(label)
        box = canvas.create_rectangle(x1 - 10, y1 - 8, x2 + 10, y2 + 8,
                                      fill="white", outline="#9d82ff", width=2)
        canvas.tag_lower(box, label)
    root.after(50, draw)


def grab(event):
    root.offset = (event.x, event.y)


def drag(event):
    root.geometry(f"+{event.x_root - root.offset[0]}+{event.y_root - root.offset[1]}")


if __name__ == "__main__":
    token = read_token()
    root = tk.Tk()
    root.overrideredirect(True)  # no title bar
    root.attributes("-topmost", True)
    try:
        root.attributes("-transparentcolor", CLEAR)
    except tk.TclError:
        pass  # not Windows: a coloured square remains
    root.geometry(f"{W}x{H}+{root.winfo_screenwidth() - W - 20}+{root.winfo_screenheight() - H - 60}")
    canvas = tk.Canvas(root, width=W, height=H, bg=CLEAR, highlightthickness=0)
    canvas.pack()
    canvas.bind("<Button-1>", grab)
    canvas.bind("<B1-Motion>", drag)
    canvas.bind("<Button-3>", lambda _: root.destroy())
    threading.Thread(target=poll, args=(token,), daemon=True).start()
    draw()
    root.mainloop()
