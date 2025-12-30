import random
import sys
from time import sleep


fire_pixels_list = []

FIRE_WIDTH = 200
FIRE_HEIGHT = 30

FIRE_INTENSITY_ASCII = " .'`^\",:;I!i~+_-?]{)(zXYJCQ0pba#M&8%"


def create_fire_data_struct():
    global fire_pixels_list
    fire_pixels_list = [0] * (FIRE_WIDTH * FIRE_HEIGHT)


def create_fire_source():
    fire_source_row = FIRE_WIDTH * (FIRE_HEIGHT - 1)
    fire_pixels_list_length = len(fire_pixels_list)

    while fire_source_row < fire_pixels_list_length:
        fire_pixels_list[fire_source_row] = 35
        fire_source_row += 1


def propagate_fire():
    for column in range(0, FIRE_WIDTH):
        for row in range(0, FIRE_HEIGHT):
            current_pixel = column * FIRE_HEIGHT + row
            update_fire_pixel_intensity(current_pixel)


def update_fire_pixel_intensity(current_pixel: int):
    bellow_pixel_index = current_pixel + FIRE_WIDTH
    if bellow_pixel_index >= FIRE_WIDTH * FIRE_HEIGHT:
        return

    decay = random.randint(1, 3)
    bellow_pixel_fire_intensity = fire_pixels_list[bellow_pixel_index - 3]
    fire_pixels_list[current_pixel] = max(0, bellow_pixel_fire_intensity - decay)


def render_fire_frame():
    frame = "\n".join(
        "".join(
            FIRE_INTENSITY_ASCII[fire_pixels_list[row * FIRE_WIDTH + column]]
            for column in range(0, FIRE_WIDTH)
        )
        for row in range(0, FIRE_HEIGHT)
    )

    sys.stdout.write("\033[H")
    sys.stdout.write(frame)
    sys.stdout.flush()


def main():
    create_fire_data_struct()
    create_fire_source()

    print("\033[2J", end="")

    while True:
        propagate_fire()
        render_fire_frame()
        sleep(1 / 20)


if __name__ == "__main__":
    main()
