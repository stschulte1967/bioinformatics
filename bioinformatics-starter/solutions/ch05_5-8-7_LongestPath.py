import sys
from lib.dp import longest_path_in_dag

# Please do not remove package declarations because these are used by the autograder.

# Insert your longest_path function here, along with any subroutines you need
def longest_path(s: int, t: int, e: dict[int, list[tuple[int, int]]]) -> tuple[int, list[int]]:
    """
    Calculate the longest path between two nodes in a weighted directed acyclic graph.

    Args:
    s (int): The starting node.
    t (int): The ending node.
    e (dict[int, list[tuple[int, int]]]): A dictionary representing the graph, where keys are nodes,
        and values are lists of tuples (neighbor, weight).

    Returns:
    tuple[int, list[int]]: A tuple containing the length of the longest path and the list of nodes in the path.
    """
    return longest_path_in_dag(s,t,e)
