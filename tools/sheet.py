from export import *

args = sys.argv[1:]
sheet = Image.new("RGB", (960, 180 * ((len(args) + 2) // 3)), (21, 27, 34))
for i, name in enumerate(args):
    for j, im in enumerate(frames(name, 2)):
        im.thumbnail((160, 160))
        sheet.paste(im, (i % 3 * 320 + 160 * j, i // 3 * 180), im)
sheet.save("work/view.png")
