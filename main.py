import tkinter as tk
from visualizer import Graph_Visualizer


if __name__ == "__main__":
    root = tk.Tk()
    app = Graph_Visualizer(root)
    root.mainloop()