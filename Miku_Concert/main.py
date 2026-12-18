
from PIL import Image
import time
import math
import sys

GIF_PATH = "assets/Miku1/m2/NoOutline/Gifs/m2UpScale.gif"
WIDTH = 36
BG = (15, 15, 25)
FPS = 30

gif = Image.open(GIF_PATH)

# Load all animation frames
frames = []

for i in range(gif.n_frames):
    gif.seek(i)

    frame = gif.convert("RGBA")
    height = int(frame.height * WIDTH / frame.width)
    frame = frame.resize((WIDTH, height))

    frames.append({
        "image": frame,
        "duration": gif.info.get("duration", 100) / 1000
    })

HEIGHT = frames[0]["image"].height

# Fixed canvas allows Miku to bob without shifting the terminal layout
canvas_height = HEIGHT + 6

if canvas_height % 2 != 0:
    canvas_height += 1

print("\033[?25l", end="")

start = time.monotonic()
frame_index = 0
frame_elapsed = 0

try:
    while True:
        elapsed = time.monotonic() - start

        # Select GIF frame using its original timing
        total_duration = sum(f["duration"] for f in frames)
        position = elapsed % total_duration

        frame_index = 0

        for i, frame in enumerate(frames):
            if position < frame["duration"]:
                frame_index = i
                break
            position -= frame["duration"]

        sprite = frames[frame_index]["image"]

        # GTA-style gentle vertical bob
        bob = round(math.sin(elapsed * 3) * 2)

        canvas = Image.new(
            "RGBA",
            (WIDTH, canvas_height),
            BG + (255,)
        )

        canvas.alpha_composite(
            sprite,
            (0, 3 + bob)
        )

        canvas = canvas.convert("RGB")
        pixels = canvas.load()

        output = []

        for y in range(0, canvas_height, 2):
            line = ""

            for x in range(WIDTH):
                top = pixels[x, y]
                bottom = pixels[x, y + 1]

                line += (
                    f"\033[38;2;{top[0]};{top[1]};{top[2]}m"
                    f"\033[48;2;{bottom[0]};{bottom[1]};{bottom[2]}m"
                    "▀"
                )

            output.append(line + "\033[0m")

        sys.stdout.write("\033[H" + "\n".join(output))
        sys.stdout.flush()

        time.sleep(1 / FPS)

except KeyboardInterrupt:
    pass

finally:
    print("\033[0m\033[?25h")
    print("\nMiku went backstage. 💙")
