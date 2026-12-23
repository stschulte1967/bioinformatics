import copy
import sys

def lcs_back_track(v: str, w: str, m: float = 1.0, mm: float = 0.0, indel: float = 0.0  )-> tuple[float,list[list[str]]]:
    len_v = len(v) + 1
    len_w = len(w) + 1
    backtrack: list[list[str]] = [["" for _ in range(len_w)] for _ in range(len_v)]
    s: list[list[float]] = [[0 for _ in range(len_w)] for _ in range(len_v)]
    for i in range(1,len_v):
        s[i][0] = s[i-1][0] - indel
        backtrack[i][0] = "|"
    for j in range(1,len_w):
            s[0][j] = s[0][j-1] - indel
            backtrack[0][j] = "-"
    for i in range(1,len_v):
        for j in range(1,len_w):
            match = -mm
            if v[i-1] == w[j-1]:
                match = m
            s[i][j] = max([s[i-1][j] - indel, s[i][j-1] - indel, s[i-1][j-1] + match])
            if s[i][j] == s[i-1][j] - indel:
                backtrack[i][j] = "|"
            elif s[i][j] == s[i][j-1] - indel:
                backtrack[i][j] = "-"
            elif s[i][j] == s[i-1][j-1] + match:
                backtrack[i][j] = "\\"
    return s[len(v)][len(w)], backtrack

def output_lcs(backtrack: list[list[str]], v:str, i:int, j:int) -> str:
    if i == 0 or j == 0:
       return ""
    if backtrack[i][j] == "|":
        return output_lcs(backtrack, v, i-1, j)
    elif backtrack[i][j] == "-":
        return output_lcs(backtrack, v, i, j-1)
    else:
        return output_lcs(backtrack, v, i-1, j-1) + v[i-1]

def output_alignments(backtrack: list[list[str]], s:str, t:str, i:int, j:int) -> tuple[str,str]:
    if i == 0 or j == 0:
        return "",""
    if backtrack[i][j] == "|":
        part1, part2 = output_alignments(backtrack, s, t, i-1, j)
        return part1 + s[i-1], part2 + "-"
    elif backtrack[i][j] == "-":
        part1, part2 = output_alignments(backtrack, s, t, i, j-1)
        return part1 + "-", part2 + t[j-1]
    elif backtrack [i][j] == "\\": 
        part1, part2 = output_alignments(backtrack, s, t, i-1, j-1)
        return part1 + s[i-1], part2 + t[j-1]
    else:
        return "",""

def output_alignments_iter(backtrack: list[list[str]], s:str, t:str, i:int, j:int) -> tuple[str,str]:
    part1 = ""
    part2 = ""
    while i >= 0 and j >= 0:
        if backtrack[i][j] == "|":
            i = i - 1
            part1 = s[i] + part1
            part2 = "-" + part2
        elif backtrack[i][j] == "-":
            j = j - 1
            part1 = "-" + part1
            part2 = t[j] + part2
        elif backtrack [i][j] == "\\":
            i = i - 1
            j = j - 1 
            part1 = s[i] + part1
            part2 = t[j] + part2
        else:
            return part1,part2
    return part1,part2


def reverse_complement(text:str) -> str:
    reverseText = ""
    for c in text[::-1]:
        match c:
            case 'A':
                reverseText += 'T'
            case 'T':
                reverseText += 'A'
            case 'C':
                reverseText += 'G'
            case 'G':
                reverseText += 'C'
            case _:
                reverseText = 'X'
    return reverseText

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

def approximate_pattern_matching(pattern: str, text: str, d: int) -> list[int]:
    positions: list[int] = []
    textlen = len(text)
    patternlen = len(pattern)
    for i in range(textlen - patternlen + 1):
        if hamming_distance(text[i:i+patternlen], pattern) <= d:
            positions.append(i)
    return positions

def approximate_pattern_count(text: str, pattern:str, d:int) -> int:
    """Count the occurrences of a pattern in a text, allowing for up to d mismatches."""
    count: int = 0
    textlen: int = len(text)
    patternlen: int  = len(pattern)
    for i in range(textlen - patternlen + 1):
        if hamming_distance(text[i:i+patternlen], pattern) <= d:
            count += 1
    return count

def frequent_words_with_mismatches(text: str, k: int, d: int) -> list[str]:
    frequentPatterns: list[str] = []
    freqMap: dict[str, int] = {}
    n = len(text)
    for i in range(n - k + 1):
        pattern = text[i:i+k]
        neighborhood = neighbors(pattern, d)
        for neighbor in neighborhood:
            if neighbor in freqMap:
                freqMap[neighbor] += 1
            else:
                freqMap[neighbor] = 1
 
    maxFreq = max(freqMap.values())
    for key, value in freqMap.items():
        if value == maxFreq:
            frequentPatterns.append(key)
    return frequentPatterns

def frequent_words_mismatches_reverse_complements(text: str, k: int, d: int) -> list[str]:
    """Find the most frequent k-mers with up to d mismatches in a text, including reverse complements."""
    frequentPatterns: list[str] = []
    freqMap: dict[str, int] = {}
    n = len(text)
    for i in range(n - k + 1):
        pattern = text[i:i+k]
        neighborhood = neighbors(pattern, d) + neighbors(reverse_complement(pattern), d)
        for neighbor in neighborhood:
            if neighbor in freqMap:
                freqMap[neighbor] += 1
            else:
                freqMap[neighbor] = 1
 
    maxFreq = max(freqMap.values())
    for key, value in freqMap.items():
        if value == maxFreq:
            frequentPatterns.append(key)
    return frequentPatterns

def motif_enumeration(dna: list[str], k: int, d: int) -> list[str]:
    """Implements the MotifEnumeration algorithm."""
    patterns: set[str] = set()
    for string in dna:
        for i in range(len(string) - k + 1):
            pattern = string[i:i+k]
            neighborhood = neighbors(pattern, d)
            for neighbour in neighborhood:
                found = True
                for string2 in dna:
                    if not any([hamming_distance(neighbour, string2[j:j+k]) <= d for j in range(len(string2) - k + 1)]):
                        found = False
                        break
                if found:
                    patterns.add(neighbour)
    return list(patterns)

def longest_path_in_dag(s: int, t: int, e: dict[int, list[tuple[int, int]]]) -> tuple[int, list[int]]:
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
        

    return (pos[t][0], order)

def local_lcs_back_track(v: str, w: str, m: float = 1.0, mm: float = 0.0, indel: float = 0.0  )-> tuple[float,list[list[str]],int,int]:
    len_v = len(v) + 1
    len_w = len(w) + 1
    max_value: float = -99999999999999
    max_i = -1
    max_j = -1
    backtrack: list[list[str]] = [["" for _ in range(len_w)] for _ in range(len_v)]
    s: list[list[float]] = [[0 for _ in range(len_w)] for _ in range(len_v)]
    for i in range(1,len_v):
        for j in range(1,len_w):
            match = -mm
            if v[i-1] == w[j-1]:
                match = m
            s[i][j] = max([0,s[i-1][j] - indel, s[i][j-1] - indel, s[i-1][j-1] + match])
            if s[i][j] == 0:
                backtrack[i][j] = ""
            if s[i][j] == s[i-1][j] - indel:
                backtrack[i][j] = "|"
            elif s[i][j] == s[i][j-1] - indel:
                backtrack[i][j] = "-"
            elif s[i][j] == s[i-1][j-1] + match:
                backtrack[i][j] = "\\"
                if s[i][j] > max_value:
                    max_i = i
                    max_j = j
                    max_value = s[i][j]
    return max_value, backtrack, max_i, max_j 