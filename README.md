# Hirst Painting Dot Grid Generator

This project recreates a grid of colored dots inspired by Damien Hirst's spot paintings using Python's turtle graphics library.

## Features
- Draws a 10x10 grid of colored dots, centered on the screen
- Each dot is randomly colored from a curated palette
- Fast drawing using a hidden turtle
- Easily customizable grid size, dot size, and color palette
- (Optional) Extracts color palettes from images using `colorgram.py`

## How It Works
- The script calculates the starting position so the grid is centered.
- The turtle moves to each dot position, draws a dot, and moves forward.
- At the end of each row, the turtle returns to the start of the next row.
- All drawing is handled by a single, fast, hidden turtle for efficiency.

## Customization
- Change `grid_size`, `gap`, or `diameter` in `main.py` for different layouts.
- Update `color_list` for different color palettes.
- Uncomment the `colorgram` code to extract your own palette from an image.

## Requirements
- Python 3.6+
- `turtle` (standard library)
- `colorgram.py` (optional, for palette extraction)

Install `colorgram.py` in your virtual environment:
```
pip install colorgram.py
```

## Usage
1. Clone this repository or copy the files to your project folder.
2. (Optional) Place your own image in the folder and update the filename in `main.py`.
3. Run the script:
```
python main.py
```
4. Click the turtle window to exit when done.

## Example Output
A 10x10 grid of colored dots, each randomly chosen from the palette, centered on the screen.

---
Inspired by Damien Hirst's spot paintings.
