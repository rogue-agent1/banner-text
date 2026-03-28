#!/usr/bin/env python3
"""banner_text - Generate ASCII art text banners."""
import sys
FONT = {c: [
    "  #  ","####  "," ### ","####  ","#####","#####"," ### ","#   #","#####","    #","#  # ","#    ","#   #","#   #"," ### ","####  "," ### ","####  "," ### ","#####","#   #","#   #","#   #","#   #","#   #","#####",
    " # # ","#   # ","#    ","#   # ","#    ","#    ","#    ","#   #","  #  ","    #","# #  ","#    ","## ##","##  #","#   #","#   # ","#   #","#   # ","#    ","  #  ","#   #","#   #","#   #"," # # "," # # ","   # ",
    "#   #","####  ","#    ","#   # ","###  ","###  ","# ## ","#####","  #  ","    #","##   ","#    ","# # #","# # #","#   #","####  ","#   #","####  "," ### ","  #  ","#   #"," # # ","# # #","  #  ","  #  ","  #  ",
    "#####","#   # ","#    ","#   # ","#    ","#    ","#  # ","#   #","  #  ","#   #","# #  ","#    ","#   #","#  ##","#   #","#     ","# # #","#  #  ","    #","  #  ","#   #"," # # ","## ##"," # # ","  #  "," #   ",
    "#   #","####  "," ### ","####  ","#####","#    "," ### ","#   #","#####"," ### ","#  # ","#####","#   #","#   #"," ### ","#     "," ## #","#   # ","#### ","  #  "," ### ","  #  ","#   #","#   #","  #  ","#####",
][i::26] for i, c in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ')}
for i, c in enumerate('0123456789'):
    FONT[c] = [' '*5]*5  # placeholder

def banner(text, char='#'):
    text = text.upper()
    rows = [''] * 5
    for c in text:
        if c == ' ':
            for r in range(5): rows[r] += '   '
        elif c in FONT:
            lines = FONT[c]
            for r in range(5):
                rows[r] += (lines[r] if r < len(lines) else '     ') + ' '
    if char != '#':
        rows = [r.replace('#', char) for r in rows]
    return '\n'.join(rows)

def box_banner(text, pad=2):
    w = len(text) + pad*2 + 2
    return f"{'#'*w}\n#{'':>{pad}}{text}{'':>{pad}}#\n{'#'*w}"

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage: banner_text.py TEXT [--char *] [--box]"); return
    char = args[args.index('--char')+1] if '--char' in args else '#'
    text = ' '.join(a for a in args if not a.startswith('--') and a != char)
    if '--box' in args:
        print(box_banner(text))
    else:
        print(banner(text, char))

if __name__ == '__main__': main()
