import random

class Food:
    def __init__(self, canvas, size):
        self.canvas = canvas
        self.size = size
        self.food = None
        self.position = (0, 0)
        # 确保画布已初始化尺寸
        self.canvas.update()
        self.create_food()

    def create_food(self):
        x = random.randint(0, (self.canvas.winfo_width() - self.size) // self.size) * self.size
        y = random.randint(0, (self.canvas.winfo_height() - self.size) // self.size) * self.size
        self.position = (x, y)
        if self.food:
            self.canvas.delete(self.food)
        color = random.choice(["red", "yellow", "blue", "green", "orange", "purple", "pink", "cyan"])
        self.food = self.canvas.create_rectangle(x, y, x + self.size, y + self.size, fill=color)

    def remove(self):
        if self.food:
            self.canvas.delete(self.food)
            self.food = None
