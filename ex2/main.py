import networkx as nx
from collections import deque

# Створення того самого графа транспортної мережі міста (метро)
def create_metro_graph():
    """Створює граф транспортної мережі з першого завдання"""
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


def dfs_path(graph, start, end, path=None, visited=None):
    """
    Алгоритм пошуку в глибину (Depth-First Search) для знаходження шляху.
    DFS досліджує граф, йдучи якомога глибше перед поверненням назад.
    """
    if path is None:
        path = []
    if visited is None:
        visited = set()
    
    path = path + [start]
    visited.add(start)
    
    # Якщо досягли цільової вершини, повертаємо шлях
    if start == end:
        return path
    
    # Досліджуємо сусідів поточного вузла
    for neighbor in graph.neighbors(start):
        if neighbor not in visited:
            result = dfs_path(graph, neighbor, end, path, visited)
            if result:
                return result
    
    # Якщо шлях не знайдено, повертаємо None
    return None


def bfs_path(graph, start, end):
    """
    Алгоритм пошуку в ширину (Breadth-First Search) для знаходження шляху.
    BFS досліджує граф рівень за рівнем, завжди знаходить найкоротший шлях (за кількістю ребер).
    """
    if start == end:
        return [start]
    
    # Черга для зберігання шляхів
    queue = deque([[start]])
    visited = {start}
    
    while queue:
        # Беремо перший шлях з черги
        path = queue.popleft()
        node = path[-1]
        
        # Перевіряємо всіх сусідів поточного вузла
        for neighbor in graph.neighbors(node):
            if neighbor == end:
                # Знайшли ціль - повертаємо шлях
                return path + [neighbor]
            
            if neighbor not in visited:
                visited.add(neighbor)
                # Додаємо новий шлях до черги
                queue.append(path + [neighbor])
    
    # Шлях не знайдено
    return None


def calculate_path_weight(graph, path):
    """Обчислює загальну вагу (час) шляху"""
    total_weight = 0
    for i in range(len(path) - 1):
        total_weight += graph[path[i]][path[i + 1]]['weight']
    return total_weight


def print_path_comparison(graph, start, end):
    """Порівнює шляхи, знайдені DFS та BFS"""
    print(f"\n{'='*70}")
    print(f"ПОШУК ШЛЯХУ: {start} → {end}")
    print(f"{'='*70}")
    
    # Знаходимо шляхи за допомогою обох алгоритмів
    dfs_result = dfs_path(graph, start, end)
    bfs_result = bfs_path(graph, start, end)
    
    if not dfs_result:
        print(f"DFS: Шлях не знайдено")
    else:
        dfs_weight = calculate_path_weight(graph, dfs_result)
        print(f"DFS (Depth-First Search):")
        print(f"   Шлях: {' → '.join(dfs_result)}")
        print(f"   Кількість станцій: {len(dfs_result)}")
        print(f"   Кількість пересадок: {len(dfs_result) - 2}")
        print(f"   Загальний час: {dfs_weight} хвилин")
    
    if not bfs_result:
        print(f"BFS: Шлях не знайдено")
    else:
        bfs_weight = calculate_path_weight(graph, bfs_result)
        print(f"\nBFS (Breadth-First Search):")
        print(f"   Шлях: {' → '.join(bfs_result)}")
        print(f"   Кількість станцій: {len(bfs_result)}")
        print(f"   Кількість пересадок: {len(bfs_result) - 2}")
        print(f"   Загальний час: {bfs_weight} хвилин")
    
    # Порівняння
    if dfs_result and bfs_result:
        print(f"\nПОРІВНЯННЯ:")
        print(f"   Різниця в кількості станцій: {abs(len(dfs_result) - len(bfs_result))}")
        print(f"   Різниця в часі: {abs(dfs_weight - bfs_weight)} хвилин")
        
        if len(dfs_result) == len(bfs_result):
            print(f"   Обидва алгоритми знайшли шлях з однаковою кількістю станцій")
        elif len(dfs_result) < len(bfs_result):
            print(f"   DFS знайшов коротший шлях за кількістю станцій")
        else:
            print(f"   BFS знайшов коротший шлях за кількістю станцій (це очікувано!)")
        
        if dfs_result == bfs_result:
            print(f"   Обидва алгоритми знайшли однаковий шлях")
        else:
            print(f"   Алгоритми знайшли різні шляхи")


def main():
    # Створюємо граф
    G = create_metro_graph()
    
    print("="*70)
    print("ПОРІВНЯННЯ АЛГОРИТМІВ DFS ТА BFS ДЛЯ ПОШУКУ ШЛЯХІВ У ГРАФІ")
    print("="*70)
    
    # Тестові випадки для порівняння
    test_cases = [
        ("Аеропорт", "Порт"),
        ("Центральна", "Театр"),
        ("Університет", "Житловий район 2"),
        ("Вокзал", "Стадіон"),
        ("Музей", "Лікарня"),
    ]
    
    # Виконуємо тести
    for start, end in test_cases:
        print_path_comparison(G, start, end)
    
    # Детальне пояснення різниці
    print(f"\n{'='*70}")
    print("ПОЯСНЕННЯ РІЗНИЦІ МІЖ DFS ТА BFS")
    print(f"{'='*70}")
    print("""
DFS (Depth-First Search - Пошук в глибину):
   • Алгоритм досліджує граф, йдучи якомога глибше по кожній гілці перед поверненням
   • Використовує стек (рекурсію) для зберігання стану
   • Може знайти довгий шлях, якщо він знаходиться на початку дослідження
   • НЕ гарантує найкоротший шлях за кількістю ребер
   • Часова складність: O(V + E), де V - вершини, E - ребра
   • Просторова складність: O(V) у найгіршому випадку

BFS (Breadth-First Search - Пошук в ширину):
   • Алгоритм досліджує граф рівень за рівнем (спочатку всі сусіди, потім сусіди сусідів)
   • Використовує чергу (queue) для зберігання стану
   • ЗАВЖДИ знаходить найкоротший шлях за кількістю ребер (але не за вагою!)
   • Гарантує мінімальну кількість пересадок у транспортній мережі
   • Часова складність: O(V + E)
   • Просторова складність: O(V) у найгіршому випадку

КЛЮЧОВА РІЗНИЦЯ:
   • BFS знаходить найкоротший шлях за КІЛЬКІСТЮ РЕБЕР (станцій)
   • DFS може знайти будь-який шлях, не обов'язково найкоротший
   • Для знаходження найкоротшого шляху за ВАГОЮ потрібен алгоритм Дейкстри

У КОНТЕКСТІ ТРАНСПОРТНОЇ МЕРЕЖІ:
   • BFS оптимальний, якщо важлива мінімальна кількість пересадок
   • DFS може знайти шлях через менш завантажені станції
   • Для мінімального часу подорожі потрібен алгоритм Дейкстри (враховує ваги)
    """)
    
    print(f"\n{'='*70}")
    print("ДОДАТКОВИЙ АНАЛІЗ: Всі можливі шляхи між двома станціями")
    print(f"{'='*70}")
    
    # Знаходимо всі прості шляхи між двома станціями для демонстрації
    start = "Аеропорт"
    end = "Порт"
    print(f"\nВсі прості шляхи між '{start}' та '{end}':")
    all_paths = list(nx.all_simple_paths(G, start, end, cutoff=10))
    
    if all_paths:
        print(f"Знайдено {len(all_paths)} шляхів:\n")
        for i, path in enumerate(all_paths[:5], 1):  # Показуємо перші 5
            weight = calculate_path_weight(G, path)
            print(f"{i}. {' → '.join(path)}")
            print(f"   Станцій: {len(path)}, Час: {weight} хв")
        
        if len(all_paths) > 5:
            print(f"\n... та ще {len(all_paths) - 5} шляхів")
        
        # Знаходимо найкоротший за кількістю ребер
        shortest_by_edges = min(all_paths, key=len)
        print(f"\nНайкоротший шлях за кількістю станцій (як BFS):")
        print(f"   {' → '.join(shortest_by_edges)} ({len(shortest_by_edges)} станцій)")
        
        # Знаходимо найкоротший за вагою (часом)
        shortest_by_weight = min(all_paths, key=lambda p: calculate_path_weight(G, p))
        print(f"\nНайкоротший шлях за часом (алгоритм Дейкстри):")
        print(f"   {' → '.join(shortest_by_weight)} ({calculate_path_weight(G, shortest_by_weight)} хв)")
    else:
        print(f"Шляхи не знайдено")


if __name__ == "__main__":
    main()

