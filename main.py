import heapq
import math
import time
import os


GRID = [
    [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
    [0, 1, 1, 0, 1, 1, 1, 0, 1, 0],
    [0, 1, 0, 0, 0, 0, 0, 0, 1, 0],
    [0, 1, 0, 1, 1, 1, 1, 0, 1, 0],
    [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
    [0, 1, 1, 1, 1, 0, 1, 1, 1, 0],
    [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
    [1, 1, 1, 0, 1, 0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]

LINHAS = len(GRID)
COLUNAS = len(GRID[0])

class Node:
    def __init__(self, x, y, parent=None):
        self.x = x
        self.y = y
        self.parent = parent
        self.g = 0  
        self.h = 0  
        self.f = 0  

    
    def __lt__(self, other):
        return self.f < other.f

def calcular_heuristica(tipo, a, b):
    dx = abs(a[0] - b[0])
    dy = abs(a[1] - b[1])
    
    if tipo == '1': 
        return dx + dy
    elif tipo == '2': 
        return math.sqrt(dx**2 + dy**2)
    elif tipo == '3': 
        return max(dx, dy)
    return 0

def get_vizinhos(node):
    vizinhos = []
    movimentos = [(-1, 0), (1, 0), (0, -1), (0, 1)] 
    
    for move in movimentos:
        nx, ny = node.x + move[0], node.y + move[1]
        
        if 0 <= nx < LINHAS and 0 <= ny < COLUNAS and GRID[nx][ny] == 0:
            vizinhos.append(Node(nx, ny, node))
            
    return vizinhos


def solve_bfs(inicio, fim):
    start_node = Node(inicio[0], inicio[1])
    end_node = Node(fim[0], fim[1])
    
    queue = [start_node] # FIFO
    visited = set()
    visited.add((start_node.x, start_node.y))
    
    nos_visitados_count = 0
    start_time = time.time()
    
    while queue:
        current_node = queue.pop(0) # Tira do início
        nos_visitados_count += 1
        
        if current_node.x == end_node.x and current_node.y == end_node.y:
            return reconstruir_caminho(current_node), nos_visitados_count, time.time() - start_time
            
        for vizinho in get_vizinhos(current_node):
            if (vizinho.x, vizinho.y) not in visited:
                visited.add((vizinho.x, vizinho.y))
                queue.append(vizinho)
                
    return None, nos_visitados_count, time.time() - start_time

def solve_greedy(inicio, fim, tipo_heuristica='1'):
    return solve_astar_logic(inicio, fim, tipo_heuristica, is_greedy=True)

def solve_astar(inicio, fim, tipo_heuristica='1'):
    return solve_astar_logic(inicio, fim, tipo_heuristica, is_greedy=False)

def solve_astar_logic(inicio, fim, tipo_heuristica, is_greedy):
    start_node = Node(inicio[0], inicio[1])
    end_node = Node(fim[0], fim[1])
    
    open_list = []
    heapq.heappush(open_list, start_node)
    
    g_score = {(start_node.x, start_node.y): 0}
    
    visited_set = set() 
    
    nos_visitados_count = 0
    start_time = time.time()
    
    while open_list:
        current_node = heapq.heappop(open_list)
        nos_visitados_count += 1
        
        if current_node.x == end_node.x and current_node.y == end_node.y:
            return reconstruir_caminho(current_node), nos_visitados_count, time.time() - start_time
        
        visited_set.add((current_node.x, current_node.y))
        
        for vizinho in get_vizinhos(current_node):
            if (vizinho.x, vizinho.y) in visited_set:
                continue
                
            tentative_g = current_node.g + 1
            
            if not is_greedy:
                if (vizinho.x, vizinho.y) in g_score and tentative_g >= g_score[(vizinho.x, vizinho.y)]:
                    continue
                g_score[(vizinho.x, vizinho.y)] = tentative_g
            
            vizinho.g = tentative_g
            vizinho.h = calcular_heuristica(tipo_heuristica, (vizinho.x, vizinho.y), (end_node.x, end_node.y))
            
            if is_greedy:
                vizinho.f = vizinho.h 
            else:
                vizinho.f = vizinho.g + vizinho.h 
            
            heapq.heappush(open_list, vizinho)
            
    return None, nos_visitados_count, time.time() - start_time

def reconstruir_caminho(no):
    path = []
    atual = no
    while atual:
        path.append((atual.x, atual.y))
        atual = atual.parent
    return path[::-1] 

def imprimir_grid_com_caminho(path, inicio, fim):
    display = [row[:] for row in GRID] 
    
    if path:
        for (x, y) in path:
            display[x][y] = '*'
            
    display[inicio[0]][inicio[1]] = 'I'
    display[fim[0]][fim[1]] = 'F'
    
    print("\n--- MAPA RESULTANTE ---")
    print("Legenda: 0=Livre, 1=Parede, *=Caminho, I=Início, F=Fim")
    print("   " + " ".join([str(i) for i in range(COLUNAS)]))
    for i, row in enumerate(display):
        line = f"{i} ["
        for cell in row:
            if cell == 1: line += " # "
            elif cell == 0: line += " . "
            else: line += f" {cell} "
        line += "]"
        print(line)

def main():
    print("=== SOLUCIONADOR DE LABIRINTOS (IA) ===")
    
    ix, iy = 0, 0
    fx, fy = 8, 9
    
    try:
        print(f"\nMapa de {LINHAS}x{COLUNAS}.")
        user_in = input("Deseja definir coordenadas personalizadas? (s/n): ")
        if user_in.lower() == 's':
            ix = int(input("Início X (linha): "))
            iy = int(input("Início Y (coluna): "))
            fx = int(input("Fim X (linha): "))
            fy = int(input("Fim Y (coluna): "))
    except ValueError:
        print("Entrada inválida. Usando padrão (0,0) -> (8,9).")

    inicio = (ix, iy)
    fim = (fx, fy)
    
    # Verificar validade
    if GRID[ix][iy] == 1 or GRID[fx][fy] == 1:
        print("Erro: O ponto de início ou fim é uma parede!")
        return

    while True:
        print("\n--- ESCOLHA O ALGORITMO ---")
        print("1. A* (A-Star)")
        print("2. Busca em Largura (BFS)")
        print("3. Busca Gulosa (Greedy)")
        print("0. Sair")
        
        opcao = input("Opção: ")
        
        path = None
        nos = 0
        tempo = 0
        nome_algo = ""
        
        if opcao == '0':
            break
            
        elif opcao == '1': # A*
            print("\nEscolha a Heurística para A*:")
            print("1. Manhattan (Recomendada)")
            print("2. Euclidiana")
            print("3. Chebyshev")
            h_op = input("Opção: ")
            nome_algo = f"A* (Heurística {h_op})"
            path, nos, tempo = solve_astar(inicio, fim, h_op)
            
        elif opcao == '2': # BFS
            nome_algo = "BFS (Largura)"
            path, nos, tempo = solve_bfs(inicio, fim)
            
        elif opcao == '3': # Gulosa
            print("\nEscolha a Heurística para Gulosa:")
            print("1. Manhattan")
            h_op = input("Opção (padrão 1): ") or '1'
            nome_algo = f"Gulosa (Heurística {h_op})"
            path, nos, tempo = solve_greedy(inicio, fim, h_op)
            
        else:
            print("Opção inválida.")
            continue
            
       
        if path:
            print(f"\n>>> SUCESSO com {nome_algo} <<<")
            print(f"Tempo de execução: {tempo:.6f} segundos") 
            print(f"Nós visitados: {nos}")                 
            print(f"Profundidade/Passos da solução: {len(path)}") 
            imprimir_grid_com_caminho(path, inicio, fim) 
        else:
            print(f"\n>>> FALHA: Nenhum caminho encontrado com {nome_algo}. <<<")

if __name__ == "__main__":
    main()