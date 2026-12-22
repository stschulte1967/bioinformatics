import sys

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
    e= dict(sorted(e.items()))
    pos: dict[int,tuple[int,int]] = {}
    pos[s] = (0,-1)
    for start, values in e.items():
        for target in values:
            end = target[0]
            weight = target[1]
            if end not in pos:
                pos[end] = (pos[start][0] + weight, start)
            elif (pos[start][0] + weight) > pos[end][0]: 
                pos[target[0]] = (pos[start][0] + weight, start)
    #print(pos)
    predecesor = pos[t][1]
    order = [t]
    while predecesor != -1:
        order = [predecesor] + order
        predecesor = pos[predecesor][1] 
        

    return (pos[t][0], order)  # Implement the function logic here
