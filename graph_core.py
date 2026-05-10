import random

def Create_empty_matrix(n):
    matrix = []
    
    for i in range(n):
        row = []
        
        for j in range(n):
            row.append(0)
        matrix.append(row)

    return matrix

def Validate_edge(u, v, n, matrix):
    if u < 0 or u >=n:
        return False
    if v < 0 or v >= n:
        return False
    if u == v:
        return False
    if matrix[u][v] == 1:
        return False
    
    return True

def Random_Graph(n):
    if n <= 0:
       print("Error: Invalid number of Vertices")
       return None, None
    
    probability = int(input("Enter probabillity of creating an edge: "))
    
    if probability < 0 or probability > 100:
        print("Error: invalid probability (it must be > 0 and < 100) ") 
        return None, None
    
    matrix = Create_empty_matrix(n)
    edges = []
    
    for i in range(n):
        for j in range(i + 1, n):
            rand_num = random.randint(0, 100)
            
            if rand_num <= probability:
                matrix[i][j] = 1
                matrix[j][i] = 1
                edges.append((i, j))
    
    return matrix, edges