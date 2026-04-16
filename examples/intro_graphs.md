# Graph Algorithms Quick Review

Prepared for CSE lab revision

---

## Representations
- **Adjacency List**: O(V + E) space, best for sparse graphs
- **Adjacency Matrix**: O(V^2) space, O(1) edge lookup

---

## Traversals
- `BFS` finds shortest paths in unweighted graphs
- `DFS` is useful for cycle detection and topological sorting

---

## Shortest Paths
- **Dijkstra**: non-negative edge weights
- **Bellman-Ford**: handles negative edges and detects negative cycles
> Pick the simplest algorithm that fits your constraints.
