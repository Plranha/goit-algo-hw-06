import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

stations = {
    1: ['Central', (0, 0)],
    2: ["East", (5, 5)], 
    3: ["West", (2, 10)],
    4: ['South', (0, -5)],
    5: ['North', (-5, 8)]
}

routes = [
    (1, 2, 5, "Маршрут 101"),    
    (1, 3, 6, "Маршрут 102"),    
    (1, 4, 8, "Маршрут 103"),    
    (1, 5, 4, "Маршрут 104"),    
    (2, 3, 7, "Маршрут 201"),    
    (4, 5, 9, "Маршрут 301"),    
]

G = nx.Graph()

for station_id, (name, pos_coords) in stations.items():
    G.add_node(station_id, name=name, pos=pos_coords)

for start, end, weight, route_name in routes:
    G.add_edge(start, end, weight=weight, route=route_name)

print("="*60)
print("ЗАВДАННЯ 2: ПОРІВНЯННЯ BFS ТА DFS")
print("="*60)

def bfs_shortest_path(graph, start, target):
    if start == target:
        return [start]
    
    queue = deque([start])
    visited = {start}
    parent = {start: None}
    
    while queue:
        current = queue.popleft()
        
        for neighbor in graph.neighbors(current):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)
                
                if neighbor == target:
                    path = []
                    node = target
                    while node is not None:
                        path.append(node)
                        node = parent[node]
                    return list(reversed(path))
    
    return []

def dfs_path(graph, start, target):
    stack = [(start, [start])]
    visited = set()
    
    while stack:
        current, path = stack.pop()
        
        if current == target:
            return path
        
        if current not in visited:
            visited.add(current)
            for neighbor in reversed(list(graph.neighbors(current))):
                if neighbor not in visited:
                    stack.append((neighbor, path + [neighbor]))
    
    return []

start_node = 1
target_node = 3

print(f"\n🔍 ПОШУК ШЛЯХУ ВІД СТАНЦІЇ {start_node} ({stations[start_node][0]}) ДО СТАНЦІЇ {target_node} ({stations[target_node][0]})")

print("\n" + "-"*40)
print("АЛГОРИТМ BFS:")
print("-"*40)
bfs_path_result = bfs_shortest_path(G, start_node, target_node)
if bfs_path_result:
    bfs_path_names = [stations[node][0] for node in bfs_path_result]
    print(f"Шлях: {' → '.join(map(str, bfs_path_result))}")
    print(f"     ({' → '.join(bfs_path_names)})")
    print(f"Довжина: {len(bfs_path_result)-1} пересадок")
else:
    print("Шлях не знайдено")

print("\n" + "-"*40)
print("АЛГОРИТМ DFS:")
print("-"*40)
dfs_path_result = dfs_path(G, start_node, target_node)
if dfs_path_result:
    dfs_path_names = [stations[node][0] for node in dfs_path_result]
    print(f"Шлях: {' → '.join(map(str, dfs_path_result))}")
    print(f"     ({' → '.join(dfs_path_names)})")
    print(f"Довжина: {len(dfs_path_result)-1} пересадок")
else:
    print("Шлях не знайдено")

print("\n" + "="*60)
print("ПОРІВНЯННЯ:")
print("="*60)

if bfs_path_result and dfs_path_result:
    bfs_length = len(bfs_path_result) - 1
    dfs_length = len(dfs_path_result) - 1
    
    print(f"\nBFS: {bfs_length} пересадок")
    print(f"DFS: {dfs_length} пересадок")
    
    if bfs_length < dfs_length:
        print(f"BFS знайшов коротший шлях")
    elif bfs_length > dfs_length:
        print(f"DFS знайшов коротший шлях")
    else:
        print(f"Обидва алгоритми знайшли шляхи однакової довжини")
    
    print(f"\nЧИ ОДНАКОВІ ШЛЯХИ?")
    if bfs_path_result == dfs_path_result:
        print(f"Так")
    else:
        print(f"Ні")
        print(f"BFS: {bfs_path_result}")
        print(f"DFS: {dfs_path_result}")

print("\n" + "-"*40)
print("ВСІ МОЖЛИВІ ШЛЯХИ:")
print("-"*40)

all_paths = list(nx.all_simple_paths(G, start_node, target_node))
print(f"Знайдено {len(all_paths)} шляхів:\n")

for i, path in enumerate(all_paths, 1):
    path_names = [stations[node][0] for node in path]
    print(f"Шлях {i}: {' → '.join(map(str, path))}")
    print(f"      ({' → '.join(path_names)})")
    print(f"      Довжина: {len(path)-1} пересадок")
    if path == bfs_path_result:
        print(f"       BFS")
    elif path == dfs_path_result:
        print(f"       DFS")
    print()

print("\n ВІЗУАЛІЗАЦІЯ ГРАФА З ШЛЯХАМИ")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

pos = nx.get_node_attributes(G, 'pos')

ax1.set_title("Шлях BFS", fontsize=14, fontweight='bold')
nx.draw_networkx_nodes(G, pos, ax=ax1, node_color='lightblue', node_size=1500)
nx.draw_networkx_edges(G, pos, ax=ax1, width=1, edge_color='gray', alpha=0.5)

if bfs_path_result:
    bfs_edges = list(zip(bfs_path_result[:-1], bfs_path_result[1:]))
    nx.draw_networkx_edges(G, pos, ax=ax1, edgelist=bfs_edges, 
                          width=3, edge_color='green', alpha=0.8)

ax2.set_title("Шлях DFS", fontsize=14, fontweight='bold')
nx.draw_networkx_nodes(G, pos, ax=ax2, node_color='lightblue', node_size=1500)
nx.draw_networkx_edges(G, pos, ax=ax2, width=1, edge_color='gray', alpha=0.5)

if dfs_path_result:
    dfs_edges = list(zip(dfs_path_result[:-1], dfs_path_result[1:]))
    nx.draw_networkx_edges(G, pos, ax=ax2, edgelist=dfs_edges, 
                          width=3, edge_color='red', alpha=0.8)

for ax in [ax1, ax2]:
    node_labels = {node: f"{node}\n{stations[node][0]}" for node in G.nodes()}
    nx.draw_networkx_labels(G, pos, ax=ax, labels=node_labels, font_size=10, font_weight='bold')
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, ax=ax, edge_labels=edge_labels, font_size=9)
    ax.set_axis_off()

plt.tight_layout()
plt.show()

print("\n" + "="*60)
print("АНАЛІЗ:")
print("="*60)

print("\n🔹 BFS:")
print("   - Завжди знаходить найкоротший шлях")
print("   - Працює рівень за рівнем")

print("\n🔹 DFS:")
print("   - Знаходить перший доступний шлях")
print("   - Може знайти довший шлях")

print("\n🔹 ВИСНОВКИ:")
print("   1. BFS гарантує найкоротший шлях")
print("   2. DFS може знайти той самий шлях")
print("   3. У більших графах різниця буде помітнішою")

print("\n" + "-"*40)
print("ДОДАТКОВИЙ ТЕСТ: ШЛЯХ 1 → 5")
print("-"*40)

start2, target2 = 1, 5
print(f"Пошук від {start2} ({stations[start2][0]}) до {target2} ({stations[target2][0]})")

bfs_path2 = bfs_shortest_path(G, start2, target2)
dfs_path2 = dfs_path(G, start2, target2)

print(f"\nBFS: {bfs_path2} ({len(bfs_path2)-1} пересадок)")
print(f"DFS: {dfs_path2} ({len(dfs_path2)-1} пересадок)")

print("\n" + "="*60)
print("ВИСНОВОК: BFS — найкоротший шлях")
print("          DFS — швидкий, але не оптимальний")
print("="*60)