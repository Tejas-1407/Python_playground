
import time
import os

frames = [
r"""
       \(^_^)/ 
        /|\
       / | \
        / \
     MIKU ♪
""",
r"""
        (^_^)
       \ | /
        \|/
        / \
       /   \
     MIKU ♪
""",
r"""
       \(^o^)/
         |
        /|\
       /   \
      /     \
     MIKU ♪
""",
r"""
        (^_^)
       /|\
        |
       / \
      /   \
     MIKU ♪
"""
]

cyan = "\033[96m"
reset = "\033[0m"

try:
    while True:
        for frame in frames:
            os.system("clear")
            print(cyan + frame + reset)
            time.sleep(0.25)

except KeyboardInterrupt:
    print("\nMiku says goodbye! 💙")
