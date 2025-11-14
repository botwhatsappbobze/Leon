# Graph Theory Solver - 2nd Year Baccalaureate
# حل مسائل نظرية الرسوم البيانية - الثانية بكالوريا

## Description / الوصف

A comprehensive Python implementation of graph theory algorithms for 2nd year Baccalaureate students, supporting common graph operations and algorithms.

برنامج شامل بلغة Python لحل مسائل نظرية الرسوم البيانية لطلاب الثانية بكالوريا، يدعم العمليات والخوارزميات الشائعة.

## Features / المميزات

### Graph Representations / تمثيل الرسوم البيانية
- Adjacency Matrix (مصفوفة الجوار)
- Adjacency List (قائمة الجوار)
- Support for directed and undirected graphs (رسوم موجهة وغير موجهة)
- Weighted edges (أضلاع موزونة)

### Graph Algorithms / خوارزميات الرسوم البيانية

1. **Traversal Algorithms / خوارزميات المسح**
   - BFS (Breadth-First Search / البحث بالعرض)
   - DFS (Depth-First Search / البحث بالعمق)

2. **Shortest Path / أقصر مسار**
   - Dijkstra's Algorithm (خوارزمية ديكسترا)
   - Get shortest path between two vertices

3. **Minimum Spanning Tree / الشجرة الجزئية الأدنى**
   - Kruskal's Algorithm (خوارزمية كروسكال)

4. **Graph Properties / خصائص الرسم البياني**
   - Vertex degrees (درجة الرؤوس)
   - Connectivity check (التحقق من الاتصال)
   - Eulerian path/circuit detection (كشف المسار/الدورة الأويلرية)
   - Degree sequence (تسلسل الدرجات)

## Installation / التثبيت

No external dependencies required! Only Python 3 standard library.

لا حاجة لمكتبات خارجية! فقط مكتبة Python 3 القياسية.

```bash
python3 graph_solver.py
```

## Usage / الاستخدام

### Running the examples / تشغيل الأمثلة

```bash
python3 graph_solver.py
```

### Creating your own graph / إنشاء رسم بياني خاص

```python
from graph_solver import Graph

# Create a graph with 6 vertices (undirected)
# إنشاء رسم بياني بـ 6 رؤوس (غير موجه)
g = Graph(6, directed=False)

# Add edges with weights
# إضافة أضلاع مع أوزان
g.add_edge(0, 1, 2)  # Edge from vertex 0 to 1 with weight 2
g.add_edge(1, 2, 3)
g.add_edge(2, 3, 1)

# Display the graph
# عرض الرسم البياني
g.display_adjacency_matrix()
g.display_adjacency_list()

# Perform BFS from vertex 0
# تنفيذ البحث بالعرض من الرأس 0
print(g.bfs(0))

# Find shortest path
# إيجاد أقصر مسار
path, distance = g.get_shortest_path(0, 5)
print(f"Path: {path}, Distance: {distance}")

# Find minimum spanning tree
# إيجاد الشجرة الجزئية الأدنى
mst, total_weight = g.kruskal_mst()
print(f"MST weight: {total_weight}")

# Check graph properties
# التحقق من خصائص الرسم البياني
print(f"Connected: {g.is_connected()}")
print(f"Has Eulerian path: {g.has_euler_path()}")
```

## Available Methods / الدوال المتاحة

### Basic Operations / العمليات الأساسية
- `add_edge(u, v, weight)` - Add an edge / إضافة ضلع
- `display_adjacency_matrix()` - Show adjacency matrix / عرض مصفوفة الجوار
- `display_adjacency_list()` - Show adjacency list / عرض قائمة الجوار

### Traversal / المسح
- `bfs(start)` - Breadth-First Search / البحث بالعرض
- `dfs(start)` - Depth-First Search / البحث بالعمق

### Shortest Path / أقصر مسار
- `dijkstra(start)` - Dijkstra's algorithm / خوارزمية ديكسترا
- `get_shortest_path(start, end)` - Get shortest path / الحصول على أقصر مسار

### Minimum Spanning Tree / الشجرة الجزئية الأدنى
- `kruskal_mst()` - Kruskal's algorithm / خوارزمية كروسكال

### Graph Properties / خصائص الرسم البياني
- `find_degree(vertex)` - Find vertex degree / إيجاد درجة الرأس
- `degree_sequence()` - Get degree sequence / الحصول على تسلسل الدرجات
- `is_connected()` - Check if connected / التحقق من الاتصال
- `has_euler_path()` - Check for Eulerian path / التحقق من المسار الأويلري
- `has_euler_circuit()` - Check for Eulerian circuit / التحقق من الدورة الأويلرية

## Example Problems / أمثلة من المسائل

The program includes two example graphs demonstrating:
- Finding shortest paths using Dijkstra
- Computing minimum spanning trees using Kruskal
- Graph traversals (BFS/DFS)
- Checking connectivity and Eulerian properties
- Computing vertex degrees

يتضمن البرنامج مثالين يوضحان:
- إيجاد أقصر المسارات باستخدام ديكسترا
- حساب الشجرة الجزئية الأدنى باستخدام كروسكال
- مسح الرسم البياني (BFS/DFS)
- التحقق من الاتصال والخصائص الأويلرية
- حساب درجات الرؤوس

## Tips for 2Bac Exam / نصائح لامتحان الثانية بكالوريا

1. Always draw the graph first / ارسم الرسم البياني أولاً
2. Label vertices clearly / سمِّ الرؤوس بوضوح
3. Show your work step by step / أظهر عملك خطوة بخطوة
4. Verify your answers / تحقق من إجاباتك
5. Practice with different graph types / تدرب على أنواع مختلفة من الرسوم البيانية

## Common Graph Theory Terms / المصطلحات الشائعة

- Vertex (Sommet) / رأس
- Edge (Arête) / ضلع
- Weight (Poids) / وزن
- Path (Chemin) / مسار
- Cycle (Cycle) / دورة
- Connected (Connexe) / متصل
- Degree (Degré) / درجة
- Adjacent (Adjacent) / مجاور

## License

Free to use for educational purposes.
