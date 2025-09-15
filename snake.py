class Snake:
    def __init__(self, canvas, size):
        self.canvas = canvas
        self.size = size
        self.body = [(100, 100), (80, 100), (60, 100)]
        self.squares = []
        self.direction = 'Right'
        self.create_snake()

    def create_snake(self):
        for x, y in self.body:
            square = self.canvas.create_rectangle(x, y, x + self.size, y + self.size, fill="green")
            self.squares.append(square)

    def move(self):
        x, y = self.body[0]
        if self.direction == 'Up':
            y -= self.size
        elif self.direction == 'Down':
            y += self.size
        elif self.direction == 'Left':
            x -= self.size
        elif self.direction == 'Right':
            x += self.size
        new_head = (x, y)
        self.body = [new_head] + self.body[:-1]
        for i, (x, y) in enumerate(self.body):
            self.canvas.coords(self.squares[i], x, y, x + self.size, y + self.size)

    def grow(self):
        tail = self.body[-1]
        self.body.append(tail)
        square = self.canvas.create_rectangle(tail[0], tail[1], tail[0] + self.size, tail[1] + self.size, fill="green")
        self.squares.append(square)

    def change_direction(self, direction):
        opposite = {'Up': 'Down', 'Down': 'Up', 'Left': 'Right', 'Right': 'Left'}
        if direction != opposite.get(self.direction):
            self.direction = direction

    def head_position(self):
        return self.body[0]

    def collision_with_self(self):
        return self.body[0] in self.body[1:]
