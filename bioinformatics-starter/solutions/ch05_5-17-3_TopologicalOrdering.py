import sys
from lib.dp import order_topological

# Please do not remove package declarations because these are used by the autograder.

# Insert your topological_ordering function here, along with any subroutines you need
def topological_ordering(graph: dict[int, list[int]]) -> list[int]:
    """
    Find a topological ordering of a directed acyclic graph.

    Args:
    graph (dict[int, list[int]]): The adjacency list of the graph. A node appears
        as a key only if it has at least one outgoing edge; nodes with no outgoing
        edges appear only inside the lists of successors.

    Returns:
    list[int]: A list holding every node of the graph exactly once, ordered so
        that every edge points from an earlier node to a later node.
    """
    return order_topological(graph)
