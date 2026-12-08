from collections import deque

def bfs(graph, start):
    """Breadth-First Search"""
    visited = [False] * len(graph)
    queue = deque([start])
    visited[start] = True
    result = []
    
    while queue:
        vertex = queue.popleft()
        result.append(vertex)
        
        for neighbor in graph[vertex]:
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)
    
    return result

def dfs(graph, start):
    """Depth-First Search (iteratif)"""
    visited = [False] * len(graph)
    stack = [start]
    result = []
    
    while stack:
        vertex = stack.pop()
        
        if not visited[vertex]:
            visited[vertex] = True
            result.append(vertex)
            
            # Tambahkan tetangga dalam urutan terbalik
            for neighbor in reversed(graph[vertex]):
                if not visited[neighbor]:
                    stack.append(neighbor)
    
    return result

# Program utama
def main():
    print("=== BFS DAN DFS IMPLEMENTASI ===")
    print("Ilham Saputra")
    print("50423612")
    
    # Input jumlah simpul
    n = int(input("Jumlah simpul: "))
    
    # Inisialisasi graf
    graph = [[] for _ in range(n)]
    
    # Input jumlah edge
    m = int(input("Jumlah edge: "))
    
    # Input edge
    print("Masukkan edge (format: u v):")
    for _ in range(m):
        u, v = map(int, input().split())
        graph[u].append(v)
        graph[v].append(u)  # Hapus baris ini untuk graf berarah
    
    # Tampilkan graf
    print("\nAdjacency List:")
    for i in range(n):
        print(f"{i}: {graph[i]}")
    
    # Input simpul awal
    start = int(input(f"\nSimpul awal (0-{n-1}): "))
    
    # Jalankan BFS dan DFS
    bfs_result = bfs(graph, start)
    dfs_result = dfs(graph, start)
    
    print(f"\nBFS dari {start}: {' -> '.join(map(str, bfs_result))}")
    print(f"DFS dari {start}: {' -> '.join(map(str, dfs_result))}")

if __name__ == "__main__":
    main()