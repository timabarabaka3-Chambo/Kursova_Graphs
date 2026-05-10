import time

def Greeedy_coloring(matrix):
    n = len(matrix)
    colors = [-1] * n
    operations_count = 0
    
    for vertex in range(n ):
        used_colors = set()
        for neighbor in range(n):
            operations_count = operations_count + 1
            if matrix[vertex][neighbor] == 1 and colors[neighbor] != -1:
                used_colors.add(colors[neighbor])
        
        color = 0
        while color in used_colors:
            operations_count = operations_count + 1
            color = color + 1
        colors[vertex] = color
    
    used_colors_count = len(set(colors))
    
    return colors, used_colors_count, operations_count

def Is_safe(vertex, color, matrix, colors):
    n = len(matrix)
    
    for neighbor in range(n):
        if matrix[vertex][neighbor] == 1:
            if colors[neighbor] == color:
                return False
    
    return True

def Backtracking_recursive(position, order, matrix, colors, max_colors, operations_count):
    operations_count = operations_count + 1
     
    if position == len(order):
        return True, operations_count

    vertex = order[position]
    
    for color in range(max_colors):
        operations_count = operations_count + 1
        if Is_safe(vertex, color, matrix, colors) == True:
            colors[vertex] = color
            
            result, operations_count = Backtracking_recursive(position + 1, order, matrix, colors, max_colors, operations_count)

            if result == True :
                return True, operations_count
            
            colors[vertex] = -1
    
    return False, operations_count

def Backtracking_common(matrix):
    n = len(matrix)
    order = []  
    
    for i in range(n):
        order.append(i)
        
    operations_count = 0
    
    for max_colors in range(1, n + 1):
        colors = [-1] * n
        
        result, operations_count = Backtracking_recursive(0, order, matrix, colors, max_colors, operations_count)
        
        if result == True:
            used_colors_count = max_colors
            return colors, used_colors_count, operations_count
    
    return None, 0, operations_count

def Get_vertex_degree(matrix, vertex):
    degree = 0
    
    n = len(matrix)
    
    for i in range(n):
        if matrix[vertex][i] == 1:
            degree = degree + 1
    
    return degree

def Sort_vertices_by_degree(matrix):
    n = len(matrix)
    
    vertices = []
    
    for vertex in range(n):
        degree = Get_vertex_degree(matrix, vertex)
        vertices.append((vertex, degree))
    
    vertices.sort(key = lambda x: x[1], reverse = True)
    order = []
    
    for vertex, degree in vertices:
        order.append(vertex)
    
    return order

def Backtracking_with_degree(matrix):
    n = len(matrix)
    order = Sort_vertices_by_degree(matrix)
    operations_count = 0
    
    for max_colors in range(1, n + 1):
        colors = [-1] * n
        
        result, operations_count = Backtracking_recursive(0, order, matrix, colors, max_colors, operations_count)
        
        if result == True:
            used_colors_count = max_colors
            
            return colors, used_colors_count, operations_count
    
    return None, 0, operations_count

def Check_color(matrix, colors):
    if colors == None:
        return False
    n = len(matrix)
    
    for i in range(n):
        for j in range(i + 1, n):
            if matrix[i][j] == 1:
                if colors[i] == colors[j]:
                    return False
    
    return True

def Run_selected_algorithm(matrix, selected_method):
    colors = []
    used_colors_count = 0
    operations_count = 0
    execution_time = 0
    correctness = False
    
    start_time = time.perf_counter()
    
    if selected_method == "Greedy":
        colors, used_colors_count, operations_count = Greeedy_coloring(matrix)

    elif selected_method == "Backtracking":
        colors, used_colors_count, operations_count = Backtracking_common(matrix)

    elif selected_method == "Backtracking with degree heuristic":
        colors, used_colors_count, operations_count = Backtracking_with_degree(matrix)

    else:
        print("Method is not selected")
        return None, 0, 0, 0, False

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    correctness = Check_color(matrix, colors)

    return colors, used_colors_count, operations_count, execution_time, correctness