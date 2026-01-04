import networkx as nx
import heapq
from collections import defaultdict

# Створення графа транспортної мережі міста (метро)
def create_metro_graph():
    """Створює граф транспортної мережі з вагами на ребрах"""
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
    
    return G


def dijkstra_algorithm(graph, start):
    """
    Алгоритм Дейкстри для знаходження найкоротших шляхів від початкової вершини до всіх інших.
    
    Алгоритм працює з графами з невід'ємними вагами ребер і знаходить найкоротші шляхи
    за мінімальною сумою ваг (у нашому випадку - мінімальний час подорожі).
    
    Повертає:
        distances: словник відстаней від start до кожної вершини
        paths: словник найкоротших шляхів від start до кожної вершини
    """
    # Ініціалізація: відстань до початкової вершини = 0, до інших = нескінченність
    distances = {node: float('inf') for node in graph.nodes()}
    distances[start] = 0
    
    # Попередники для відновлення шляху
    previous = {node: None for node in graph.nodes()}
    
    # Пріоритетна черга: (відстань, вершина)
    priority_queue = [(0, start)]
    visited = set()
    
    while priority_queue:
        # Беремо вершину з найменшою відстанню
        current_distance, current_node = heapq.heappop(priority_queue)
        
        # Пропускаємо, якщо вже оброблено з меншою відстанню
        if current_node in visited:
            continue
        
        visited.add(current_node)
        
        # Оновлюємо відстані до сусідів
        for neighbor in graph.neighbors(current_node):
            if neighbor in visited:
                continue
            
            # Вага ребра між current_node та neighbor
            edge_weight = graph[current_node][neighbor]['weight']
            new_distance = current_distance + edge_weight
            
            # Якщо знайшли коротший шлях, оновлюємо
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_node
                heapq.heappush(priority_queue, (new_distance, neighbor))
    
    # Відновлення шляхів
    paths = {}
    for node in graph.nodes():
        if distances[node] == float('inf'):
            paths[node] = None
        else:
            path = []
            current = node
            while current is not None:
                path.append(current)
                current = previous[current]
            paths[node] = list(reversed(path))
    
    return distances, paths


def find_all_shortest_paths(graph):
    """
    Знаходить найкоротші шляхи між всіма парами вершин за допомогою алгоритму Дейкстри.
    
    Повертає:
        all_distances: словник словників {start: {end: distance}}
        all_paths: словник словників {start: {end: path}}
    """
    all_distances = {}
    all_paths = {}
    
    print("Обчислення найкоротших шляхів між всіма парами вершин...")
    nodes = list(graph.nodes())
    
    for i, start in enumerate(nodes, 1):
        distances, paths = dijkstra_algorithm(graph, start)
        all_distances[start] = distances
        all_paths[start] = paths
        print(f"  Оброблено {i}/{len(nodes)} вершин...", end='\r')
    
    print(f"\n  Готово! Оброблено {len(nodes)} вершин.")
    return all_distances, all_paths


def print_distance_matrix(all_distances, stations):
    """Виводить матрицю відстаней між всіма парами вершин"""
    print("\n" + "="*80)
    print("МАТРИЦЯ НАЙКОРОТШИХ ВІДСТАНЕЙ (час у хвилинах)")
    print("="*80)
    
    # Заголовок
    print(f"{'З/До':<25}", end="")
    for station in stations[:10]:  # Показуємо перші 10 для читабельності
        print(f"{station[:8]:>8}", end="")
    print("...")
    print("-" * 80)
    
    # Рядки матриці
    for start in stations[:10]:  # Показуємо перші 10
        print(f"{start:<25}", end="")
        for end in stations[:10]:
            dist = all_distances[start][end]
            if dist == float('inf'):
                print(f"{'∞':>8}", end="")
            else:
                print(f"{dist:>8.0f}", end="")
        print("...")
    
    print("...")
    print("\n(Показано перші 10x10 станцій для читабельності)")


def print_detailed_paths(all_distances, all_paths, graph):
    """Виводить детальну інформацію про найкоротші шляхи"""
    print("\n" + "="*80)
    print("ДЕТАЛЬНА ІНФОРМАЦІЯ ПРО НАЙКОРОТШІ ШЛЯХИ")
    print("="*80)
    
    # Вибір кількох цікавих маршрутів для демонстрації
    interesting_routes = [
        ("Аеропорт", "Порт"),
        ("Центральна", "Театр"),
        ("Університет", "Житловий район 2"),
        ("Вокзал", "Стадіон"),
        ("Музей", "Лікарня"),
        ("Північна", "Південна"),
        ("Порт", "Аеропорт"),
    ]
    
    for start, end in interesting_routes:
        if start not in all_paths or end not in all_paths[start]:
            continue
        
        path = all_paths[start][end]
        distance = all_distances[start][end]
        
        if path is None:
            print(f"\n{start} → {end}: Шлях не існує")
            continue
        
        print(f"\n{start} → {end}:")
        print(f"  Найкоротший час: {distance:.0f} хвилин")
        print(f"  Кількість станцій: {len(path)}")
        print(f"  Маршрут: {' → '.join(path)}")
        
        # Детальна інформація про кожен сегмент
        total_time = 0
        for i in range(len(path) - 1):
            segment_time = graph[path[i]][path[i + 1]]['weight']
            total_time += segment_time
            print(f"    {path[i]} → {path[i + 1]}: {segment_time} хв")
        print(f"  Загальний час: {total_time} хвилин")


def print_statistics(all_distances, graph):
    """Виводить статистику про відстані в графі"""
    print("\n" + "="*80)
    print("СТАТИСТИКА ВІДСТАНЕЙ")
    print("="*80)
    
    # Збираємо всі відстані (виключаючи нескінченні та нульові)
    all_dists = []
    for start in all_distances:
        for end, dist in all_distances[start].items():
            if dist != float('inf') and dist > 0:
                all_dists.append(dist)
    
    if all_dists:
        print(f"\nМінімальна відстань між двома станціями: {min(all_dists):.0f} хвилин")
        print(f"Максимальна відстань між двома станціями: {max(all_dists):.0f} хвилин")
        print(f"Середня відстань між станціями: {sum(all_dists) / len(all_dists):.2f} хвилин")
    
    # Знаходимо найвіддаленіші пари станцій
    max_distance = max(all_dists) if all_dists else 0
    farthest_pairs = []
    for start in all_distances:
        for end, dist in all_distances[start].items():
            if dist == max_distance:
                farthest_pairs.append((start, end))
    
    if farthest_pairs:
        print(f"\nНайвіддаленіші пари станцій ({max_distance:.0f} хвилин):")
        for start, end in farthest_pairs[:5]:  # Показуємо перші 5
            print(f"  {start} ↔ {end}")


def compare_with_networkx(graph, all_distances, all_paths):
    """Порівнює наші результати з вбудованим алгоритмом NetworkX"""
    print("\n" + "="*80)
    print("ПОРІВНЯННЯ З ВБУДОВАНИМ АЛГОРИТМОМ NETWORKX")
    print("="*80)
    
    # Використовуємо вбудований алгоритм Дейкстри NetworkX
    nx_distances = dict(nx.all_pairs_dijkstra_path_length(graph, weight='weight'))
    nx_paths = dict(nx.all_pairs_dijkstra_path(graph, weight='weight'))
    
    # Порівнюємо результати для кількох випадків
    test_pairs = [
        ("Аеропорт", "Порт"),
        ("Центральна", "Театр"),
        ("Університет", "Житловий район 2"),
    ]
    
    print("\nПеревірка правильності реалізації:")
    all_correct = True
    
    for start, end in test_pairs:
        our_dist = all_distances[start][end]
        nx_dist = nx_distances[start][end]
        our_path = all_paths[start][end]
        nx_path = nx_paths[start][end]
        
        match = (our_dist == nx_dist) and (our_path == nx_path)
        status = "Y" if match else "N"
        
        print(f"\n{status} {start} → {end}:")
        print(f"  Наша відстань: {our_dist:.0f}, NetworkX: {nx_dist:.0f}")
        print(f"  Наш шлях: {' → '.join(our_path)}")
        print(f"  NetworkX шлях: {' → '.join(nx_path)}")
        
        if not match:
            all_correct = False
    
    if all_correct:
        print("\nВсі результати співпадають з NetworkX! Реалізація правильна.")
    else:
        print("\nЗнайдено розбіжності. Потрібна перевірка.")


def main():
    # Створюємо граф
    G = create_metro_graph()
    
    print("="*80)
    print("АЛГОРИТМ ДЕЙКСТРИ ДЛЯ ЗНАХОДЖЕННЯ НАЙКОРОТШИХ ШЛЯХІВ")
    print("="*80)
    print(f"\nГраф містить {G.number_of_nodes()} вершин та {G.number_of_edges()} ребер")
    print("Вага ребер представляє час подорожі між станціями (у хвилинах)")
    
    # Знаходимо всі найкоротші шляхи
    all_distances, all_paths = find_all_shortest_paths(G)
    
    # Виводимо матрицю відстаней
    stations = list(G.nodes())
    print_distance_matrix(all_distances, stations)
    
    # Виводимо детальну інформацію про шляхи
    print_detailed_paths(all_distances, all_paths, G)
    
    # Виводимо статистику
    print_statistics(all_distances, G)
    
    # Порівнюємо з NetworkX
    compare_with_networkx(G, all_distances, all_paths)
    

if __name__ == "__main__":
    main()

