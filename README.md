# Pixel Art

A small interactive pixel-art drawing application built with Python and John Zelle's `graphics.py` library. Click colors from a palette, paint a 16×16 grid, and press **DRAW** to render a scaled-down preview of your creation.

## Demo

<!-- Replace this with a real screenshot once you have one.
     Save your image as docs/screenshot.png (or update the path below). -->
![Pixel Art screenshot](docs/screenshot.png)

> _Screenshot placeholder — drop a `screenshot.png` into a `docs/` folder and it will show up here._

The window is split into two areas:

- A **16×16 canvas** of squares you paint by clicking.
- A **control panel** along the bottom with a color palette and a **DRAW** button.
- A small **preview box** (bottom-right) where a miniature version of your art is rendered when you press DRAW.

## Features

- Click-to-paint on a 16×16 grid of squares.
- Six-color palette (black, grey, white, and red/yellow/green — a nod to the Ghanaian flag colors).
- Selected color highlights with a red outline so you always know what you're painting with.
- A DRAW button that renders a pixel-scale preview of the full canvas.

## Requirements

- Python 3.x
- [`graphics.py`](https://mcsp.wartburg.edu/zelle/python/graphics.py) — John Zelle's graphics library

`graphics.py` is **not** part of the standard library. Download it and place it in the same folder as the project files (it is not included in this repo).

## Setup

There are no `pip`-installable dependencies — the only external file is `graphics.py`, which you grab directly from the author's site:

```bash
# from inside the project folder
curl -O https://mcsp.wartburg.edu/zelle/python/graphics.py
# or on Windows PowerShell:
# Invoke-WebRequest https://mcsp.wartburg.edu/zelle/python/graphics.py -OutFile graphics.py
```

A `requirements.txt` is included for convention, but it only documents that the standard library plus `graphics.py` are all you need.

## Files

| File | Description |
|------|-------------|
| `Pixelart.py` | Main application (Square, Canvas, Controls, and PixelArt classes). |
| `button.py` | Reusable `Button` class used for the DRAW button. |
| `graphics.py` | Zelle graphics library (download separately — see above). |

## How to run

1. Make sure `Pixelart.py`, `button.py`, and `graphics.py` are all in the same directory.
2. Run:

   ```bash
   python Pixelart.py
   ```

## How to use

1. **Pick a color** by clicking a square in the palette. The chosen color gets a red outline.
2. **Paint** by clicking squares on the canvas — each click fills the clicked square with the current color.
3. Switch colors and keep painting as much as you like.
4. Press **DRAW** to render a miniature preview of your art in the bottom-right box.
5. Close the window to quit.

## Notes

- This was originally a course assignment. The blocking `getMouse()` call inside `drawPixelArt` was removed so that, after pressing DRAW, a single click on a color registers immediately (previously it required two clicks).

## Author

Philips Ametsikor
