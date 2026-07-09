import imageio.v3 as iio
from PIL import Image

filenames = ["team-pic1.png", "team-pic2.png"]

images = []

with Image.open(filenames[0]) as first:
    size = first.size

for filename in filenames:
    img = Image.open(filename)
    img = img.resize(size)
    images.append(img)

iio.imwrite("team.gif", images, duration=500, loop=0)
