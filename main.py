import tkinter as tk
from game import Game

if __name__ == "__main__":
    root = tk.Tk()
    root.title("贪吃蛇游戏")
    game = Game(root)
    root.mainloop()
