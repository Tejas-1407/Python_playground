
from PIL import Image

path = "assets/Miku1/m1/NoOutline/Gifs/m1UpScale.gif"

miku = Image.open(path)

print("Dimensions:", miku.size)
print("Animation frames:", miku.n_frames)
print("Format:", miku.format)

for frame in range(miku.n_frames):
    miku.seek(frame)
    print("Frame", frame + 1, "loaded")
