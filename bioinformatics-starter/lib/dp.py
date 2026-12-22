import copy
import sys

def lcs_back_track(v: str, w: str)->list[list[str]]:
    len_v = len(v) + 1
    len_w = len(w) + 1
    backtrack: list[list[str]] = [["" for _ in range(len_w)] for _ in range(len_v)]
    s: list[list[int]] = [[0 for _ in range(len_w)] for _ in range(len_v)]
    for i in range(1,len_v):
        for j in range(1,len_w):
            match = 0
            if v[i-1] == w[j-1]:
                match = 1
            s[i][j] = max([s[i-1][j], s[i][j-1], s[i-1][j-1] + match])
            if s[i][j] == s[i-1][j]:
                backtrack[i][j] = "|"
            elif s[i][j] == s[i][j-1]:
                backtrack[i][j] = "-"
            elif s[i][j] == s[i-1][j-1] + match:
                backtrack[i][j] = "\\"
    return backtrack

def output_lcs(backtrack: list[list[str]], v:str, i:int, j:int) -> str:
    if i == 0 or j == 0:
       return ""
    if backtrack[i][j] == "|":
        return output_lcs(backtrack, v, i-1, j)
    elif backtrack[i][j] == "-":
        return output_lcs(backtrack, v, i, j-1)
    else:
        return output_lcs(backtrack, v, i-1, j-1) + v[i-1]

def hamming_distance(s1: str,s2: str) -> int:
    """Calculate the Hamming distance between two strings."""
    n = len(s1)
    distance = 0
    for i in range(n):
        if s1[i] != s2[i]:
            distance += 1
    return distance

def neighbors(pattern: str, d:int) -> list[str]:
    if d == 0:
        return [pattern]
    if len(pattern) == 1:
        return ['A', 'C', 'G', 'T']
    neighborhood: list[str] = []
    suffixNeighbors: list[str] = neighbors(pattern[1:], d)
    for text in suffixNeighbors:
        if hamming_distance(pattern[1:], text) < d:
            for x in ['A', 'C', 'G', 'T']:
                neighborhood.append(x + text)
        else:
            neighborhood.append(pattern[0] + text)
    return neighborhood

"""
Graph oriented helper functions
"""

def nodes_without_incoming_edges(graph: dict[int, list[int]]) -> list[int]:
    nodes: list[int] = list(graph.keys())
    for successors in graph.values():
        for successor in successors:
            if successor not in nodes:
                nodes.append(successor)

    nodes_with_incoming_edges = {
        successor
        for successors in graph.values()
        for successor in successors
    }
    return [node for node in nodes if node not in nodes_with_incoming_edges]

def has_incoming_edges(graph: dict[int, list[int]], node: int) -> bool:
    return any(node in sublist for sublist in graph.values())

def order_topological(graph: dict[int, list[int]]) -> list[int]:
    d = copy.deepcopy(graph)
    new_order: list[int] = []
    candidates = nodes_without_incoming_edges(d)
    while len(candidates) > 0:
        node = candidates[0]
        new_order.append(node)
        candidates.remove(node)
        if node in d:
            #print(d)
            while node in d:
                successor = d[node][0]
                d[node].remove(successor)
                #print(d[node])
                if not has_incoming_edges(d, successor):
                    candidates.append(successor)
                if len(d[node]) == 0:
                    d.pop(node)
    if len(d.keys()) > 0:
        sys.exit("graph is not a DAG") 
    return new_order

