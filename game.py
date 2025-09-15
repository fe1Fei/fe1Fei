import tkinter as tk
from snake import Snake
from food import Food

class Game:
    def __init__(self, root):
        self.width = 400
        self.height = 400
        self.size = 20
        self.score = 0
        self.is_running = True
        self.root = root
        self.canvas = tk.Canvas(root, width=self.width, height=self.height, bg="black")
        self.canvas.pack()
        self.snake = Snake(self.canvas, self.size)
        self.food = Food(self.canvas, self.size)
        self.root.bind("<KeyPress>", self.on_key_press)
        self.update()

    def update(self):
        if not self.is_running:
            return
        self.snake.move()
        if self.check_collision():
            self.game_over()
            return
        if self.snake.head_position() == self.food.position:
            self.snake.grow()
            self.food.create_food()
            self.score += 1
        self.root.after(100, self.update)

    def check_collision(self):
        x, y = self.snake.head_position()
        if x < 0 or x >= self.width or y < 0 or y >= self.height:
            return True
        if self.snake.collision_with_self():
            return True
        return False

    def game_over(self):
        self.is_running = False
        self.canvas.create_text(self.width // 2, self.height // 2, text="游戏结束", fill="white", font=("Arial", 24))

    def on_key_press(self, event):
        key = event.keysym
        if key in ["Up", "Down", "Left", "Right"]:
            self.snake.change_direction(key)
