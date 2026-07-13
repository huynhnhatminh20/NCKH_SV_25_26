from dataclasses import dataclass, field
from typing import Dict, List, Set

import numpy as np


@dataclass
class RaptorNode:
    text: str
    index: int
    children: Set[int] = field(default_factory=set)
    embeddings: np.ndarray = None
    layer: int = 0

    def __repr__(self):
        return f"RaptorNode(index={self.index}, layer={self.layer}, len={len(self.text)})"


@dataclass
class RaptorTree:
    all_nodes: Dict[int, RaptorNode] = field(default_factory=dict)
    root_nodes: Dict[int, RaptorNode] = field(default_factory=dict)
    leaf_nodes: Dict[int, RaptorNode] = field(default_factory=dict)
    num_layers: int = 0
    layer_to_nodes: Dict[int, List[RaptorNode]] = field(default_factory=dict)

