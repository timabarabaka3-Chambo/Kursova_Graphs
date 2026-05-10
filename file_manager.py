def Save_results_to_path(file_path, matrix, edges, selected_method, colors,
                         used_colors_count, operations_count, execution_time, correctness):

    file = open(file_path, "w", encoding="utf-8")

    vertex_count = len(matrix)
    edge_count = len(edges)

    file.write("RESULTS OF GRAPH COLORING\n")
    file.write("=========================\n\n")

    file.write("Number of vertices: " + str(vertex_count) + "\n")
    file.write("Number of edges: " + str(edge_count) + "\n\n")

    file.write("Edges:\n")
    for edge in edges:
        file.write(str(edge[0]) + " - " + str(edge[1]) + "\n")

    file.write("\nAdjacency matrix:\n")
    for row in matrix:
        for value in row:
            file.write(str(value) + " ")
        file.write("\n")

    file.write("\nSelected method: " + str(selected_method) + "\n\n")

    file.write("Coloring result:\n")
    for i in range(len(colors)):
        file.write("Vertex " + str(i) + " -> Color " + str(colors[i]) + "\n")

    file.write("\nUsed colors count: " + str(used_colors_count) + "\n")
    file.write("Operations count: " + str(operations_count) + "\n")
    file.write("Execution time: " + str(execution_time) + " seconds\n")
    file.write("Correct coloring: " + str(correctness) + "\n")

    file.close()