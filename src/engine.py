
from __future__ import annotations

from collections import defaultdict, deque
from .models import Edge


class LineageGraph:
    def __init__(self, edges: list[Edge]) -> None:
        self.forward: dict[str, list[str]] = defaultdict(list)
        self.reverse: dict[str, list[str]] = defaultdict(list)
        for edge in edges:
            self.forward[edge.source].append(edge.target)
            self.reverse[edge.target].append(edge.source)

    def downstream(self, node: str) -> list[str]:
        visited: set[str] = set()
        queue: deque[str] = deque([node])
        while queue:
            current = queue.popleft()
            for child in self.forward.get(current, []):
                if child not in visited:
                    visited.add(child)
                    queue.append(child)
        return sorted(visited)

    def upstream(self, node: str) -> list[str]:
        visited: set[str] = set()
        queue: deque[str] = deque([node])
        while queue:
            current = queue.popleft()
            for parent in self.reverse.get(current, []):
                if parent not in visited:
                    visited.add(parent)
                    queue.append(parent)
        return sorted(visited)

    def blast_radius(self, node: str) -> dict[str, object]:
        downstream_nodes = self.downstream(node)
        return {
            "node": node,
            "downstream_count": len(downstream_nodes),
            "affected_assets": downstream_nodes,
        }
