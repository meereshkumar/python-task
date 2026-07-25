import random
import tkinter as tk


class SnakeGame:
    def __init__(self, root):
        self.root = root
        self.root.title('Snake Game')
        self.root.configure(bg='black')

        self.width = 500
        self.height = 500
        self.cell_size = 20
        self.speed = 120

        self.canvas = tk.Canvas(root, width=self.width, height=self.height, bg='black', highlightthickness=0)
        self.canvas.pack()

        self.score_var = tk.StringVar(value='Score: 0 | High Score: 0')
        tk.Label(root, textvariable=self.score_var, fg='white', bg='black', font=('Arial', 14, 'bold')).pack(pady=5)

        self.restart_button = tk.Button(
            root,
            text='Play Again',
            command=self.restart_game,
            fg='white',
            bg='green',
            font=('Arial', 12, 'bold'),
            relief='raised',
        )
        self.restart_button.pack(pady=5)
        self.restart_button.pack_forget()

        self.high_score = 0
        self.game_over = False

        self.reset_game()
        self.root.bind('<KeyPress>', self.on_key_press)
        self.start_game()

    def reset_game(self):
        self.direction = 'Right'
        self.next_direction = 'Right'
        self.snake = [(4, 4), (3, 4), (2, 4)]
        self.food = self.create_food()
        self.score = 0
        self.score_var.set(f'Score: {self.score} | High Score: {self.high_score}')

    def start_game(self):
        self.game_over = False
        self.restart_button.pack_forget()
        self.draw()
        self.root.after(self.speed, self.game_loop)

    def restart_game(self):
        self.reset_game()
        self.start_game()

    def create_food(self):
        while True:
            food = (
                random.randint(0, (self.width // self.cell_size) - 1),
                random.randint(0, (self.height // self.cell_size) - 1),
            )
            if food not in self.snake:
                return food

    def on_key_press(self, event):
        if self.game_over:
            return

        key = event.keysym
        if key == 'Up' and self.direction != 'Down':
            self.next_direction = 'Up'
        elif key == 'Down' and self.direction != 'Up':
            self.next_direction = 'Down'
        elif key == 'Left' and self.direction != 'Right':
            self.next_direction = 'Left'
        elif key == 'Right' and self.direction != 'Left':
            self.next_direction = 'Right'

    def game_loop(self):
        if self.game_over:
            return

        self.direction = self.next_direction
        head_x, head_y = self.snake[0]

        if self.direction == 'Up':
            new_head = (head_x, head_y - 1)
        elif self.direction == 'Down':
            new_head = (head_x, head_y + 1)
        elif self.direction == 'Left':
            new_head = (head_x - 1, head_y)
        else:
            new_head = (head_x + 1, head_y)

        self.snake = [new_head] + self.snake[:-1]

        if self.is_collision(new_head):
            self.game_over = True
            if self.score > self.high_score:
                self.high_score = self.score
            self.score_var.set(f'Score: {self.score} | High Score: {self.high_score}')
            self.show_game_over_screen()
            return

        if new_head == self.food:
            self.snake.append(self.snake[-1])
            self.score += 1
            self.score_var.set(f'Score: {self.score} | High Score: {self.high_score}')
            self.food = self.create_food()

        self.draw()
        self.root.after(self.speed, self.game_loop)

    def show_game_over_screen(self):
        self.canvas.delete('all')
        self.canvas.create_text(self.width // 2, self.height // 2 - 40, text='Game Over', fill='red', font=('Arial', 24, 'bold'))
        self.canvas.create_text(self.width // 2, self.height // 2, text=f'Your Score: {self.score}', fill='white', font=('Arial', 16, 'bold'))
        self.canvas.create_text(self.width // 2, self.height // 2 + 30, text=f'High Score: {self.high_score}', fill='yellow', font=('Arial', 16, 'bold'))
        self.restart_button.pack()

    def is_collision(self, head):
        x, y = head
        if x < 0 or y < 0 or x >= self.width // self.cell_size or y >= self.height // self.cell_size:
            return True
        if head in self.snake[1:]:
            return True
        return False

    def draw(self):
        self.canvas.delete('all')

        for x in range(0, self.width, self.cell_size):
            self.canvas.create_line(x, 0, x, self.height, fill='#222')
        for y in range(0, self.height, self.cell_size):
            self.canvas.create_line(0, y, self.width, y, fill='#222')

        for x, y in self.snake:
            self.canvas.create_rectangle(
                x * self.cell_size,
                y * self.cell_size,
                (x + 1) * self.cell_size,
                (y + 1) * self.cell_size,
                fill='green',
                outline='black',
            )

        food_x, food_y = self.food
        self.canvas.create_oval(
            food_x * self.cell_size,
            food_y * self.cell_size,
            (food_x + 1) * self.cell_size,
            (food_y + 1) * self.cell_size,
            fill='red',
        )


if __name__ == '__main__':
    root = tk.Tk()
    root.resizable(False, False)
    SnakeGame(root)
    root.mainloop()
