import tkinter as tk
from PIL import Image, ImageDraw, ImageFont

PIXEL =5
GAP = 2

BG = "#0353FA"
FG = "#FFFFFF"

CANVAS_W = 1400
CANVAS_H =468

FONT_SIZE = 80

root = tk.Tk()
root.title("Digital Text Display")
root.configure(bg=BG)

entry = tk.Entry(root, font=("Consolas", 18), width=60)
entry.pack(pady=15)
entry.insert(0, "Type anything...")

canvas = tk.Canvas(
    root,
    width=CANVAS_W,
    height=CANVAS_H,
    bg=BG,
    highlightthickness=0
)
canvas.pack()

try:
    font = ImageFont.truetype("Consolas.ttf", FONT_SIZE)
except:
    font = ImageFont.load_default()

def draw_pixel(x, y):
    canvas.create_rectangle(
        x,
        y,
        x + PIXEL,
        y + PIXEL,
        fill=FG,
        outline=""
    )

def render(event=None):
    canvas.delete("all")
    text = entry.get()

    img = Image.new("1", (CANVAS_W, CANVAS_H), 0)
    draw = ImageDraw.Draw(img)
    draw.text((20, 40), text, font=font, fill=1)

    pixels = img.load()

    for y in range(0, CANVAS_H):
        for x in range(0, CANVAS_W):
            if pixels[x, y]:
                px = x * (PIXEL + GAP) 
                py = y * (PIXEL + GAP)
                draw_pixel(px, py)

entry.bind("<KeyRelease>", render)
render()
root.mainloop()












