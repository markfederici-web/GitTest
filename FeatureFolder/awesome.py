import colorsys
import math
import random
import shutil
import time


class Particle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.reset()

    def reset(self):
        angle = random.uniform(0, math.tau)
        speed = random.uniform(0.2, 1.1)
        self.x = self.width / 2
        self.y = self.height / 2
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed * 0.5
        self.life = random.randint(18, 48)
        self.hue = random.random()

    def update(self):
        self.vx += random.uniform(-0.08, 0.08)
        self.vy += random.uniform(-0.08, 0.08)
        self.vx *= 0.98
        self.vy *= 0.98
        self.x += self.vx
        self.y += self.vy
        self.life -= 1

        if (self.life <= 0 or self.x < 0 or self.x >= self.width
                or self.y < 0 or self.y >= self.height):
            self.reset()


def ansi_color(hue, brightness):
    red, green, blue = colorsys.hsv_to_rgb(hue % 1, 0.9, brightness)
    return f"\033[38;2;{int(red * 255)};{int(green * 255)};{int(blue * 255)}m"


def main():
    size = shutil.get_terminal_size((80, 24))
    width = max(40, size.columns)
    height = max(12, size.lines - 2)
    particles = [Particle(width, height) for _ in range(min(350, width * height // 8))]

    print("\033[?25l", end="")
    try:
        while True:
            canvas = [[" " for _ in range(width)] for _ in range(height)]
            colors = [[None for _ in range(width)] for _ in range(height)]

            for particle in particles:
                particle.update()
                x = int(particle.x)
                y = int(particle.y)
                if 0 <= x < width and 0 <= y < height:
                    canvas[y][x] = "•"
                    colors[y][x] = ansi_color(particle.hue + time.time() * 0.08, 1.0)

            lines = []
            for row, color_row in zip(canvas, colors):
                line = ""
                for char, color in zip(row, color_row):
                    line += (color if color else "\033[90m") + char
                lines.append(line)

            print("\033[H" + "\n".join(lines) + "\033[0m", end="", flush=True)
            time.sleep(0.03)
    except KeyboardInterrupt:
        print("\n\033[0m\033[?25hThanks for watching!", flush=True)


if __name__ == "__main__":
    main()
