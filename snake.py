import os
import random
import sys
import time
import msvcrt


class SnakeGame:
    def __init__(self, width=20, height=20):
        self.width = width
        self.height = height
        self.snake = [(width // 2, height // 2)]
        self.direction = (1, 0)
        self.food = self.spawn_food()
        self.score = 0

    def spawn_food(self):
        while True:
            position = (
                random.randint(0, self.width - 1),
                random.randint(0, self.height - 1),
            )
            if position not in self.snake:
                return position

    def draw(self):
        os.system("cls")
        print("Snake Game")
        print("Use W/A/S/D to move and Q to quit")
        for y in range(self.height):
            row = []
            for x in range(self.width):
                if (x, y) == self.food:
                    row.append("●")
                elif (x, y) in self.snake:
                    row.append("█" if (x, y) == self.snake[0] else "■")
                else:
                    row.append(".")
            print("".join(row))
        print("Score:", self.score)

    def play(self):
        while True:
            self.draw()

            if msvcrt.kbhit():
                key = msvcrt.getwch().lower()
                if key == "q":
                    print("You quit the game.")
                    sys.exit(0)

                moves = {"w": (-1, 0), "s": (1, 0), "a": (0, -1), "d": (0, 1)}
                if key in moves:
                    new_direction = moves[key]
                    opposite = (-self.direction[0], -self.direction[1])
                    if new_direction != opposite:
                        self.direction = new_direction

            head_x, head_y = self.snake[0]
            next_x = (head_x + self.direction[0]) % self.width
            next_y = (head_y + self.direction[1]) % self.height
            new_head = (next_x, next_y)

            if new_head in self.snake[:-1]:
                self.draw()
                print("Game Over! Final score:", self.score)
                return

            self.snake.insert(0, new_head)
            if new_head == self.food:
                self.score += 1
                self.food = self.spawn_food()
            else:
                self.snake.pop()

            time.sleep(0.2)


if __name__ == "__main__":
    SnakeGame().play()
