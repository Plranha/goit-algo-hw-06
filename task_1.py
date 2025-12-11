import networkx as nx
import matplotlib.pyplot as plt

stations = {
    1: ['Central', (0, 0)],
    2: ["East", (5, 5)], 
    3: ["West", (2,10)],
    4: ['South', (0,-5)],
    5: ['North',(-5,8)]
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

print("==Аналіз==")
print(f"Кількість станція: {G.number_of_nodes()}")
print(f"Кількість маршрутів: {G.number_of_edges()}")
print(f"Ступінь вершин: {dict(G.degree())}")


pos = nx.get_node_attributes(G, 'pos')


plt.figure(figsize=(8, 8)) 
nx.draw_networkx_nodes(G, pos, node_color='lightblue', node_size=1500)
nx.draw_networkx_edges(G, pos, width=3, edge_color='gray')  

node_labels = {}
for node in G.nodes():
    node_name = G.nodes[node]['name']
    node_labels[node] = f"{node}\n{node_name}"

nx.draw_networkx_labels(G, pos, labels=node_labels, font_size=15, font_weight='bold')


if G.edges():
    edge_labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=11)
    
    for i, (u, v, data) in enumerate(G.edges(data=True)):
        route_name = data['route']
        x = (pos[u][0] + pos[v][0]) / 2
        y = (pos[u][1] + pos[v][1]) / 2 - 0.3  # Збільшено зсув
        plt.text(x, y, route_name, fontsize=12, color='darkred', ha='center', 
                bbox=dict(facecolor='white', alpha=0.7))  # Додано фон

plt.title("Транспортна мережа міста", fontsize=18, fontweight='bold')    
plt.axis("off")
plt.tight_layout()  # Додано для кращого розташування
plt.show()

print("--Аналіз інформації--")
print("Станції:")
for node in G.nodes(data=True):
    print(f"ID {node[0]}: {node[1]['name']} (позиція: {node[1]['pos']})")
    
print("\nМаршрути:")
for u, v, data in G.edges(data=True):
    print(f"  {u} ↔ {v}: вага={data['weight']}, маршрут='{data['route']}'")