import imageio.v3 as iio

filenames = [
    'Create GIF/RacoonPic1.jpeg',
    'Create GIF/RacoonPic2.jpeg'
]

images = []
for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite('Racoon.gif', images, duration=500, loop=0)
