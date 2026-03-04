"""Simple in-project schema definitions for memory graph nodes and edges.
"""
from dataclasses import dataclass, field
from typing import Dict, Any, List


@dataclass
class Node:
    id: str
    text: str
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass
class Edge:
    source: str
    target: str
    weight: float = 1.0


@dataclass
class MemoryGraph:
    nodes: List[Node] = field(default_factory=list)
    edges: List[Edge] = field(default_factory=list)

    def to_dict(self):
        return {
            "nodes": [vars(n) for n in self.nodes],
            "edges": [vars(e) for e in self.edges],
        }
