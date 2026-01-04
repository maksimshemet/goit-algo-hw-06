import networkx as nx
import matplotlib.pyplot as plt

# Створення графа транспортної мережі міста (метро)
G = nx.Graph()

# Додавання станцій метро (вершини)
stations = [
    "Центральна", "Північна", "Південна", "Східна", "Західна",
    "Університет", "Аеропорт", "Вокзал", "Парк", "Стадіон",
    "Музей", "Театр", "Бібліотека", "Школа", "Лікарня",
    "Торговий центр", "Порт", "Промзона", "Житловий район 1", "Житловий район 2"
]

G.add_nodes_from(stations)

# Додавання ліній метро (ребра з вагами - час у хвилинах)
metro_lines = [
    # Червона лінія
    ("Центральна", "Північна", 3),
    ("Північна", "Університет", 4),
    ("Університет", "Аеропорт", 5),
    ("Центральна", "Південна", 3),
    ("Південна", "Вокзал", 2),
    ("Вокзал", "Порт", 4),
    
    # Синя лінія
    ("Центральна", "Східна", 2),
    ("Східна", "Парк", 3),
    ("Парк", "Стадіон", 2),
    ("Центральна", "Західна", 2),
    ("Західна", "Музей", 3),
    ("Музей", "Театр", 1),
    
    # Зелена лінія
    ("Університет", "Бібліотека", 2),
    ("Бібліотека", "Школа", 3),
    ("Школа", "Лікарня", 2),
    ("Лікарня", "Торговий центр", 3),
    
    # Жовта лінія
    ("Парк", "Житловий район 1", 4),
    ("Житловий район 1", "Промзона", 5),
    ("Промзона", "Житловий район 2", 4),
    ("Житловий район 2", "Аеропорт", 3),
    
    # Пересадки між лініями
    ("Центральна", "Університет", 2),
    ("Парк", "Музей", 3),
    ("Вокзал", "Торговий центр", 4),
]

# Додавання ребер з вагами
for u, v, weight in metro_lines:
    G.add_edge(u, v, weight=weight)

# Візуалізація графа
plt.figure(figsize=(16, 12))
pos = nx.spring_layout(G, k=2, iterations=50, seed=42)

# Малювання графа
nx.draw_networkx_nodes(G, pos, node_color='lightblue', 
                       node_size=1500, alpha=0.9)
nx.draw_networkx_edges(G, pos, width=2, alpha=0.6, edge_color='gray')
nx.draw_networkx_labels(G, pos, font_size=8, font_weight='bold')

# Додавання ваг на ребрах
edge_labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=7)

plt.title("Транспортна мережа міста (Метро)", fontsize=16, fontweight='bold', pad=20)
plt.axis('off')
plt.tight_layout()
plt.savefig('metro_network.png', dpi=300, bbox_inches='tight')
print("Граф збережено у файл 'metro_network.png'")
plt.show()

# Аналіз основних характеристик
print("\n" + "="*60)
print("АНАЛІЗ ОСНОВНИХ ХАРАКТЕРИСТИК ГРАФА")
print("="*60)

# 1. Кількість вершин та ребер
num_nodes = G.number_of_nodes()
num_edges = G.number_of_edges()
print(f"\n1. Кількість вершин (станцій): {num_nodes}")
print(f"2. Кількість ребер (з'єднань): {num_edges}")

# 2. Ступінь вершин
degrees = dict(G.degree())
print(f"\n3. Ступінь вершин:")
print("-" * 40)
sorted_degrees = sorted(degrees.items(), key=lambda x: x[1], reverse=True)
for station, degree in sorted_degrees:
    print(f"   {station:25s}: {degree}")

# 3. Статистика ступенів
degree_values = list(degrees.values())
print(f"\n4. Статистика ступенів:")
print(f"   Мінімальний ступінь: {min(degree_values)}")
print(f"   Максимальний ступінь: {max(degree_values)}")
print(f"   Середній ступінь: {sum(degree_values) / len(degree_values):.2f}")

# 4. Центральні вершини (найбільший ступінь)
max_degree = max(degree_values)
central_stations = [station for station, deg in degrees.items() if deg == max_degree]
print(f"\n5. Найбільш центральні станції (ступінь {max_degree}):")
for station in central_stations:
    print(f"   - {station}")

# 5. Щільність графа
density = nx.density(G)
print(f"\n6. Щільність графа: {density:.4f}")
print(f"   (0 = немає з'єднань, 1 = повний граф)")

# 6. Чи є граф зв'язним
is_connected = nx.is_connected(G)
print(f"\n7. Граф є зв'язним: {'Так' if is_connected else 'Ні'}")

# 7. Діаметр та радіус (якщо граф зв'язний)
if is_connected:
    diameter = nx.diameter(G)
    radius = nx.radius(G)
    print(f"   Діаметр графа: {diameter}")
    print(f"   Радіус графа: {radius}")

# 8. Середня довжина найкоротшого шляху
if is_connected:
    avg_path_length = nx.average_shortest_path_length(G)
    print(f"\n8. Середня довжина найкоротшого шляху: {avg_path_length:.2f}")

# 9. Коефіцієнт кластеризації
clustering = nx.clustering(G)
avg_clustering = nx.average_clustering(G)
print(f"\n9. Коефіцієнт кластеризації:")
print(f"   Середній коефіцієнт кластеризації: {avg_clustering:.4f}")
print(f"   Найвищий коефіцієнт кластеризації:")
max_clust = max(clustering.values())
for station, clust in clustering.items():
    if clust == max_clust:
        print(f"     {station}: {clust:.4f}")

# 10. Центральність (betweenness centrality)
betweenness = nx.betweenness_centrality(G)
sorted_betweenness = sorted(betweenness.items(), key=lambda x: x[1], reverse=True)
print(f"\n10. Топ-5 станцій за центральністю (betweenness):")
for i, (station, cent) in enumerate(sorted_betweenness[:5], 1):
    print(f"    {i}. {station}: {cent:.4f}")

print("\n" + "="*60)

