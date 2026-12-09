# Mini Matrix
# A matrix-inspired terminal animation.
# Generates random characters with varying line lengths and times delays to create a scrolling digital effect.
# Press Ctrl+C to stop the animation
import random
import os
import time
os.system("color 2")
characters = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ!$%*@"
while True:
    for i in range(random.randint(10, 40)):
        print(random.choice(characters), end="")
    print()
    time.sleep(random.uniform(0.02, 0.1))
     