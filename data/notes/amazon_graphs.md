company: Amazon
year: 2026
topic: graphs
difficulty: medium
source: my_notes_amazon_graphs.md
---
## Number of islands
Count connected components of a grid using DFS or BFS. Mark visited cells so each island is counted once. Time O(m*n), space O(m*n) for recursion in the worst case.

## Course schedule
Model prerequisites as a directed graph and detect a cycle with topological sort (Kahn's algorithm). If a cycle exists, the courses cannot all be finished.

## Sliding window technique
Keep a window [l, r] over an array and move r forward while the window is valid, then move l to restore validity. Used for longest substring without repeating characters. O(n) time.
