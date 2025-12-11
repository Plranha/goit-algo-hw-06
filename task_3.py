import networkx as nx
import matplotlib.pyplot as plt
import heapq

class DijkstraAlgorithm:
    def __init__(self, graph):
        self.graph = graph
    
    def dijkstra(self, start_node):
        distances = {node: float('inf') for node in self.graph.nodes()}
        distances[start_node] = 0
        
        previous = {node: None for node in self.graph.nodes()}
        priority_queue = [(0, start_node)]
        visited = set()
        
        while priority_queue:
            current_distance, current_node = heapq.heappop(priority_queue)
            
            if current_node in visited:
                continue
            
            visited.add(current_node)
            
            for neighbor in self.graph.neighbors(current_node):
                if neighbor in visited:
                    continue
                
                weight = self.graph[current_node][neighbor].get('weight', 1)
                distance = current_distance + weight
                
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous[neighbor] = current_node
                    heapq.heappush(priority_queue, (distance, neighbor))
        
        return distances, previous
    
    def get_shortest_path(self, start_node, target_node):
        distances, previous = self.dijkstra(start_node)
        
        path = []
        current_node = target_node
        
        while current_node is not None:
            path.append(current_node)
            current_node = previous[current_node]
        
        path.reverse()
        
        if path[0] != start_node:
            return None, float('inf')
        
        return path, distances[target_node]
    
    def find_all_shortest_paths(self):
        result = {}
        nodes = list(self.graph.nodes())
        
        for i in range(len(nodes)):
            for j in range(i + 1, len(nodes)):
                start = nodes[i]
                end = nodes[j]
                path, distance = self.get_shortest_path(start, end)
                
                if path:
                    result[(start, end)] = (path, distance)
        
        return result
    
    def print_all_shortest_paths(self):
        all_paths = self.find_all_shortest_paths()
        
        print("=" * 60)
        print("НАЙКОРОТШІ ШЛЯХИ МІЖ УСІМА ВЕРШИНАМИ ГРАФА")
        print("=" * 60)
        
        for (start, end), (path, distance) in sorted(all_paths.items()):
            print(f"\nВід '{start}' до '{end}':")
            print(f"  Шлях: {' → '.join(path)}")
            print(f"  Довжина: {distance}")
        
        print("\n" + "=" * 60)

def create_graph():
    G = nx.Graph()
    
    edges_with_weights = [
        ('A', 'B', 4),
        ('A', 'C', 2),
        ('B', 'C', 1),
        ('B', 'D', 5),
        ('C', 'D', 8),
        ('C', 'E', 10),
        ('D', 'E', 2),
        ('D', 'F', 6),
        ('E', 'F', 3)
    ]
    
    for u, v, weight in edges_with_weights:
        G.add_edge(u, v, weight=weight)
    
    return G

if __name__ == "__main__":
    G = create_graph()
    
    print("Інформація про граф:")
    print(f"Кількість вершин: {G.number_of_nodes()}")
    print(f"Кількість ребер: {G.number_of_edges()}")
    print(f"Вершини: {list(G.nodes())}")
    print("Ребра з вагами:")
    for u, v, data in G.edges(data=True):
        print(f"  {u} - {v}: вага = {data['weight']}")
    
    dijkstra = DijkstraAlgorithm(G)
    
    print("\n" + "=" * 60)
    print("Застосування алгоритму Дейкстри:")
    print("=" * 60)
    
    dijkstra.print_all_shortest_paths()
    
    print("\n" + "=" * 60)
    print("Приклад конкретного шляху:")
    print("=" * 60)
    
    start_node = 'A'
    target_node = 'F'
    path, distance = dijkstra.get_shortest_path(start_node, target_node)
    
    if path:
        print(f"\nНайкоротший шлях від '{start_node}' до '{target_node}':")
        print(f"Шлях: {' → '.join(path)}")
        print(f"Загальна довжина: {distance}")
        
        print("\nПроміжні відстані:")
        distances, _ = dijkstra.dijkstra(start_node)
        for node, dist in sorted(distances.items()):
            print(f"  Відстань до '{node}': {dist}")
    else:
        print(f"Шляху від '{start_node}' до '{target_node}' не існує")
    
    try:
        plt.figure(figsize=(10, 8))
        pos = nx.spring_layout(G, seed=42)
        
        nx.draw_networkx_nodes(G, pos, node_color='lightblue', 
                              node_size=2000, alpha=0.8)
        nx.draw_networkx_edges(G, pos, width=2, alpha=0.5, edge_color='gray')
        nx.draw_networkx_labels(G, pos, font_size=16, font_weight='bold')
        
        edge_labels = nx.get_edge_attributes(G, 'weight')
        nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=12)
        
        if path:
            path_edges = list(zip(path[:-1], path[1:]))
            nx.draw_networkx_edges(G, pos, edgelist=path_edges, 
                                  width=3, alpha=0.8, edge_color='red')
            nx.draw_networkx_nodes(G, pos, nodelist=path, 
                                  node_color='red', node_size=2000, alpha=0.8)
        
        plt.title("Граф з вагами на ребрах (червоний - найкоротший шлях A→F)")
        plt.axis('off')
        plt.tight_layout()
        plt.show()
        
    except Exception as e:
        print(f"Помилка при візуалізації: {e}")
        print("Переконайтеся, що встановлено matplotlib: pip install matplotlib")