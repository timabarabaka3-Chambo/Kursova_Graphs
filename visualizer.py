import random
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from graph_core import Create_empty_matrix, Validate_edge
from coloring import Run_selected_algorithm
from file_manager import Save_results_to_path

class Graph_Visualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Graph Coloring Visualization")
        self.root.geometry("1250x720")

        self.graph_matrix = []
        self.edges = []
        self.vertex_count = 0

        self.coloring_result = []
        self.selected_method = None
        self.used_colors_count = 0
        self.operations_count = 0
        self.execution_time = 0.0
        self.correctness = False

        self.canvas = None

        self.create_interface()

    def create_interface(self):
        self.left_frame = tk.Frame(self.root, width=360)
        self.left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

        self.right_frame = tk.Frame(self.root)
        self.right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        title_label = tk.Label(
            self.left_frame,
            text="Graph Coloring",
            font=("Arial", 16, "bold")
        )
        title_label.pack(pady=10)

        tk.Label(self.left_frame, text="Number of vertices:").pack(anchor="w")
        self.vertex_entry = tk.Entry(self.left_frame)
        self.vertex_entry.pack(fill=tk.X, pady=3)

        tk.Label(self.left_frame, text="Probability for random graph (0-100):").pack(anchor="w")
        self.probability_entry = tk.Entry(self.left_frame)
        self.probability_entry.pack(fill=tk.X, pady=3)

        tk.Label(
            self.left_frame,
            text="Manual edges:\nWrite one edge per line, for example: 0 1",
            justify=tk.LEFT
        ).pack(anchor="w", pady=(10, 0))

        self.edges_text = tk.Text(self.left_frame, height=8)
        self.edges_text.pack(fill=tk.X, pady=3)

        tk.Button(
            self.left_frame,
            text="Create graph manually",
            command=self.create_manual_graph
        ).pack(fill=tk.X, pady=4)

        tk.Button(
            self.left_frame,
            text="Generate random graph",
            command=self.create_random_graph
        ).pack(fill=tk.X, pady=4)

        tk.Button(
            self.left_frame,
            text="Load example graph",
            command=self.load_example_graph
        ).pack(fill=tk.X, pady=4)

        tk.Button(
            self.left_frame,
            text="Show input graph",
            command=self.show_input_graph
        ).pack(fill=tk.X, pady=4)

        tk.Label(self.left_frame, text="Choose coloring method:").pack(anchor="w", pady=(10, 0))

        self.method_combo = ttk.Combobox(
            self.left_frame,
            values=[
                "Greedy",
                "Backtracking",
                "Backtracking with degree heuristic"
            ],
            state="readonly"
        )
        self.method_combo.pack(fill=tk.X, pady=3)
        self.method_combo.current(0)

        tk.Button(
            self.left_frame,
            text="Run coloring algorithm",
            command=self.run_algorithm
        ).pack(fill=tk.X, pady=4)

        tk.Button(
            self.left_frame,
            text="Show colored graph",
            command=self.show_colored_graph
        ).pack(fill=tk.X, pady=4)

        tk.Button(
            self.left_frame,
            text="Save results to file",
            command=self.save_results_to_file
        ).pack(fill=tk.X, pady=4)

        tk.Button(
            self.left_frame,
            text="Clear graph area",
            command=self.clear_graph_area
        ).pack(fill=tk.X, pady=4)

        tk.Label(self.left_frame, text="Program output:").pack(anchor="w", pady=(10, 0))

        self.result_text = tk.Text(self.left_frame, height=12)
        self.result_text.pack(fill=tk.BOTH, expand=True, pady=5)

    def write_result(self, text):
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert(tk.END, text)

    def reset_coloring_data(self):
        self.coloring_result = []
        self.selected_method = None
        self.used_colors_count = 0
        self.operations_count = 0
        self.execution_time = 0.0
        self.correctness = False

    def create_manual_graph(self):
        try:
            n = int(self.vertex_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Number of vertices must be an integer.")
            return

        if n <= 0:
            messagebox.showerror("Error", "Number of vertices must be greater than 0.")
            return

        matrix = Create_empty_matrix(n)
        edges = []

        raw_edges = self.edges_text.get("1.0", tk.END).strip()

        if raw_edges != "":
            lines = raw_edges.splitlines()

            for line_number, line in enumerate(lines, start=1):
                parts = line.split()

                if len(parts) != 2:
                    messagebox.showerror(
                        "Error",
                        "Incorrect edge format in line " + str(line_number)
                    )
                    return

                try:
                    u = int(parts[0])
                    v = int(parts[1])
                except ValueError:
                    messagebox.showerror(
                        "Error",
                        "Edge must contain only integer vertex numbers."
                    )
                    return

                if Validate_edge(u, v, n, matrix) == False:
                    messagebox.showerror(
                        "Error",
                        "Incorrect edge in line " + str(line_number)
                    )
                    return

                matrix[u][v] = 1
                matrix[v][u] = 1
                edges.append((u, v))

        self.graph_matrix = matrix
        self.edges = edges
        self.vertex_count = n

        self.reset_coloring_data()

        self.write_result(
            "Manual graph created.\n\n"
            "Vertices: " + str(self.vertex_count) + "\n"
            "Edges: " + str(len(self.edges)) + "\n"
        )

    def create_random_graph(self):
        try:
            n = int(self.vertex_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Number of vertices must be an integer.")
            return

        try:
            probability = int(self.probability_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Probability must be an integer.")
            return

        if n <= 0:
            messagebox.showerror("Error", "Number of vertices must be greater than 0.")
            return

        if probability < 0 or probability > 100:
            messagebox.showerror("Error", "Probability must be from 0 to 100.")
            return

        matrix = Create_empty_matrix(n)
        edges = []

        for i in range(n):
            for j in range(i + 1, n):
                random_number = random.randint(0, 100)

                if random_number <= probability:
                    matrix[i][j] = 1
                    matrix[j][i] = 1
                    edges.append((i, j))

        self.graph_matrix = matrix
        self.edges = edges
        self.vertex_count = n

        self.reset_coloring_data()

        self.write_result(
            "Random graph generated.\n\n"
            "Vertices: " + str(self.vertex_count) + "\n"
            "Edges: " + str(len(self.edges)) + "\n"
            "Probability: " + str(probability) + "%\n"
        )

    def load_example_graph(self):
        self.vertex_entry.delete(0, tk.END)
        self.vertex_entry.insert(0, "6")

        self.probability_entry.delete(0, tk.END)
        self.probability_entry.insert(0, "40")

        self.edges_text.delete("1.0", tk.END)
        self.edges_text.insert(
            tk.END,
            "0 1\n"
            "0 2\n"
            "0 5\n"
            "1 2\n"
            "1 3\n"
            "2 3\n"
            "2 4\n"
            "3 4\n"
            "3 5\n"
            "4 5\n"
        )

        self.create_manual_graph()

    def create_graph_from_matrix(self):
        graph = nx.Graph()

        n = len(self.graph_matrix)

        for i in range(n):
            graph.add_node(i)

        for i in range(n):
            for j in range(i + 1, n):
                if self.graph_matrix[i][j] == 1:
                    graph.add_edge(i, j)

        return graph

    def show_input_graph(self):
        if not self.graph_matrix:
            messagebox.showerror("Error", "Create or generate a graph first.")
            return

        graph = self.create_graph_from_matrix()

        self.draw_graph(
            graph=graph,
            title="Input graph",
            node_colors="lightblue"
        )

    def run_algorithm(self):
        if not self.graph_matrix:
            messagebox.showerror("Error", "Create or generate a graph first.")
            return

        self.selected_method = self.method_combo.get()

        colors, used_colors_count, operations_count, execution_time, correctness = Run_selected_algorithm(
            self.graph_matrix,
            self.selected_method
        )

        if colors is None:
         messagebox.showerror("Error", "Coloring was not completed.")
         return

        self.coloring_result = colors
        self.used_colors_count = used_colors_count
        self.operations_count = operations_count
        self.execution_time = execution_time
        self.correctness = correctness

        self.write_result(
            "Coloring completed.\n\n"
            "Method: " + str(self.selected_method) + "\n"
            "Vertices: " + str(self.vertex_count) + "\n"
            "Edges: " + str(len(self.edges)) + "\n"
            "Coloring result: " + str(self.coloring_result) + "\n"
            "Used colors: " + str(self.used_colors_count) + "\n"
            "Operations count: " + str(self.operations_count) + "\n"
            "Execution time: " + str(round(self.execution_time, 6)) + " seconds\n"
            "Correct coloring: " + str(self.correctness) + "\n"
        )


    def show_colored_graph(self):
        if not self.graph_matrix:
            messagebox.showerror("Error", "Create or generate a graph first.")
            return

        if not self.coloring_result:
            messagebox.showerror("Error", "Run coloring algorithm first.")
            return

        if len(self.coloring_result) != len(self.graph_matrix):
            messagebox.showerror("Error", "Coloring result does not match graph size.")
            return

        graph = self.create_graph_from_matrix()

        color_palette = [
            "red",
            "green",
            "blue",
            "yellow",
            "orange",
            "purple",
            "pink",
            "brown",
            "gray",
            "cyan",
            "gold",
            "violet"
        ]

        node_colors = []

        for color_number in self.coloring_result:
            real_color = color_palette[color_number % len(color_palette)]
            node_colors.append(real_color)

        self.draw_graph(
            graph=graph,
            title="Colored graph",
            node_colors=node_colors
        )

    def draw_graph(self, graph, title, node_colors):
        self.clear_graph_area()

        figure = plt.Figure(figsize=(8, 6), dpi=100)
        axis = figure.add_subplot(111)

        position = nx.spring_layout(graph, seed=42)

        nx.draw(
            graph,
            pos=position,
            ax=axis,
            with_labels=True,
            node_color=node_colors,
            node_size=900,
            font_size=12,
            font_weight="bold",
            edge_color="black"
        )

        axis.set_title(title)

        self.canvas = FigureCanvasTkAgg(figure, master=self.right_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def clear_graph_area(self):
        for widget in self.right_frame.winfo_children():
            widget.destroy()

    def save_results_to_file(self):
        if not self.graph_matrix:
            messagebox.showerror("Error", "Graph is not created.")
            return

        if not self.coloring_result:
            messagebox.showerror("Error", "Run coloring algorithm first.")
            return

        file_path = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt")]
        )

        if file_path == "":
            return

        try:
            Save_results_to_path(
                file_path,
                self.graph_matrix,
                self.edges,
                self.selected_method,
                self.coloring_result,
                self.used_colors_count,
                self.operations_count,
                self.execution_time,
                self.correctness
            )

            messagebox.showinfo("Success", "Results saved successfully.")

        except Exception as error:
            messagebox.showerror("Error", "File was not saved.\n" + str(error))
